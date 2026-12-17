"""In-memory fake-only history fixtures; no server, provider or launcher."""
import copy
import io
import json
from types import SimpleNamespace
import unittest

from lifecycle_recorder import PendingRecorder
from rehearse_lifecycle import start, turn_reply
from runner import Refusal
from study_adapter import Items, Wire
from study_history import fresh_thread, history_request, reconcile_history
from test_study_adapter import events


def sample(order='response_first', view='summary'):
    thread={'id':'fake-thread','ephemeral':False,'historyMode':'paginated','turns':[]}
    collector=Items();recorder=PendingRecorder(thread['id'],2,None)
    initial=(turn_reply(),start()) if order=='response_first' else (start(),turn_reply())
    for frame in initial:recorder.feed(json.dumps(frame))
    frames=events(order)
    for frame in frames[:-1]:collector.event(frame['method'],frame['params'])
    terminal=copy.deepcopy(frames[-1]);turn=terminal['params']['turn']
    full=dict(copy.deepcopy(turn),itemsView='full',startedAt=100,completedAt=101,durationMs=1000)
    turn.update(itemsView=view,items=full['items'][-1:] if view=='summary' else [],
                startedAt=100,completedAt=101,durationMs=1000)
    recorder.feed(json.dumps(terminal));recorder.finish()
    return thread,recorder,collector,terminal,{'data':[full],'nextCursor':None,'backwardsCursor':'opaque'}


class HistoryTests(unittest.TestCase):
    def test_one_complete_page_both_orders_and_views(self):
        for order in ('response_first','event_first'):
            for view in ('summary','notLoaded'):
                with self.subTest(order=order,view=view):
                    thread,recorder,items,terminal,page=sample(order,view)
                    wire=Wire(SimpleNamespace(stdin=io.BytesIO(),stdout=io.BytesIO(
                        (json.dumps({'id':3,'result':page})+'\n').encode())),10,lambda:0)
                    wire.send(history_request(fresh_thread(thread)))
                    receipt=reconcile_history(thread,recorder,items,terminal,wire.response(3))
                    self.assertEqual(json.loads(wire.proc.stdin.getvalue()),history_request(thread['id']))
                    self.assertEqual((receipt['tools'],receipt['tool_failures'],receipt['usage_updates']),(3,1,2))
                    self.assertFalse(receipt['runnable']);self.assertFalse(receipt['provider_admission_known'])

    def test_history_refuses_unbound_or_wrong_thread(self):
        for mode in ('ephemeral','legacy','preexisting','unbound','foreign','terminal_thread','not_closed'):
            thread,recorder,items,terminal,page=sample()
            if mode=='ephemeral':thread['ephemeral']=True
            if mode=='legacy':thread['historyMode']='legacy'
            if mode=='preexisting':thread['turns']=[{}]
            if mode=='unbound':recorder=PendingRecorder(thread['id'],2,None);recorder.feed(json.dumps(start()));recorder.finish()
            if mode=='foreign':thread['id']='other-thread'
            if mode=='terminal_thread':terminal['params']['threadId']='other-thread'
            if mode=='not_closed':recorder.closed=False
            with self.subTest(mode=mode),self.assertRaises(Refusal):reconcile_history(thread,recorder,items,terminal,page)

    def test_history_refuses_incomplete_or_conflicting_page(self):
        for mode in ('empty','extra_turn','cursor','bad_backwards','wrong_id','summary','not_loaded','missing_item',
                     'duplicate_item','extra_item','changed_item','failed','timing','foreign_field','missing_view',
                     'bad_summary','hidden_summary','summary_tool'):
            thread,recorder,items,terminal,page=sample();full=page['data'][0]
            if mode=='empty':page['data']=[]
            if mode=='extra_turn':page['data'].append(copy.deepcopy(full))
            if mode=='cursor':page['nextCursor']='next'
            if mode=='bad_backwards':page['backwardsCursor']=42
            if mode=='wrong_id':full['id']='other-turn'
            if mode=='summary':full['itemsView']='summary'
            if mode=='not_loaded':full['itemsView']='notLoaded'
            if mode=='missing_item':full['items'].pop(0)
            if mode=='duplicate_item':full['items'].append(copy.deepcopy(full['items'][0]))
            if mode=='extra_item':full['items'].append(dict(full['items'][0],id='extra'))
            if mode=='changed_item':full['items'][0]['command']='changed'
            if mode=='failed':full['status']='failed'
            if mode=='timing':full['durationMs']=999
            if mode=='foreign_field':full['unknown']=True
            if mode=='missing_view':del full['itemsView']
            if mode=='bad_summary':terminal['params']['turn']['items']= [dict(full['items'][-1],text='changed')]
            if mode=='hidden_summary':terminal['params']['turn']['itemsView']='notLoaded'
            if mode=='summary_tool':terminal['params']['turn']['items']=[full['items'][0]]
            with self.subTest(mode=mode),self.assertRaises(Refusal):reconcile_history(thread,recorder,items,terminal,page)

    def test_history_response_wire_refuses_without_replay(self):
        for line in (b'',b'{"id":2,"result":{}}\n',b'{"id":3,"id":3,"result":{}}\n',
                     b'{"id":3,"error":{"code":-1,"message":"synthetic"}}\n',
                     b'{"method":"unexpected","params":{}}\n'):
            wire=Wire(SimpleNamespace(stdin=io.BytesIO(),stdout=io.BytesIO(line)),10,lambda:0)
            wire.send(history_request('fake-thread'))
            with self.subTest(line=line),self.assertRaises((Refusal,ValueError)):wire.response(3)
            self.assertEqual(len(wire.proc.stdin.getvalue().splitlines()),1)


if __name__=='__main__':unittest.main()
