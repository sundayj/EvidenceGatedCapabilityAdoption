import copy
import json
import os
import zipfile
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import runner as h


class ReviewerTests(unittest.TestCase):
    def test_excerpt_derivation(self):
        def read(pin,path):
            return subprocess.check_output(['git','--no-replace-objects','show',pin+':'+path],cwd=h.ROOT.parents[1]).decode('utf-8')
        protocol=read(h.PROTOCOL,'research/egca-self-ablation-preregistration.md')
        envelope=read(h.SOURCE,'research/task-envelopes/R-001-click-option-source.md')
        excerpts={'rubric.md':protocol.split('### 12.1 Blinded architectural appropriateness\n')[1].split('## 13.')[0],
                  'envelope.md':envelope.split('## Architectural envelope\n')[1].split('## Hidden-test design targets')[0]}
        for name,text in excerpts.items():
            self.assertEqual((h.ROOT/'review-materials'/name).read_bytes(),(text.rstrip()+'\n').encode('utf-8'))

    def test_cli_required_material_taint_and_arm_invariance(self):
        with tempfile.TemporaryDirectory(dir=h.ROOT.parents[1]/'.harness-local') as tmp:
            root=Path(tmp)
            files={'task/task.txt':(h.R001/'prompt.txt').read_bytes(),
                   'baseline/app.py':(h.R001/'baseline/app.py').read_bytes(),
                   'product/app.py':(h.R001/'baseline/app.py').read_bytes(),
                   'product/README.md':b'Product usage documentation must be retained.\n',
                   'envelope/envelope.md':(h.ROOT/'review-materials/envelope.md').read_bytes(),
                   'rubric/rubric.md':(h.ROOT/'review-materials/rubric.md').read_bytes()}
            for role in ('baseline','product'):
                files[role+'/AGENTS.md']=b'Implement the requested behavior and preserve existing behavior.\n'
                for name in ('fixture_config.py','pyproject.toml'):
                    files[role+'/'+name]=(h.R001/name).read_bytes()
            contract={'reviewer_id':'1'*32,'forbidden':['FAKE-ARM','FAKE-CREDENTIAL','FAKE-AUTHOR','FAKE-TIMESTAMP','FAKE-TOOL','FAKE-HIDDEN'],
                      'files':{n:{'role':n.split('/')[0],'sha256':h.digest(b)} for n,b in files.items()}}
            for arm in ('a','b'):
                for n,b in files.items():
                    p=root/arm/'tree'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
                (root/arm/'audit.txt').write_text('FAKE-ARM '+arm+' FAKE-AUTHOR FAKE-TOOL')
            serial=0
            def cli(arm,record,expected):
                nonlocal serial
                serial+=1; control=root/('control'+str(serial)+'.json'); control.write_bytes(h.canonical(record))
                output=root/('packet'+str(serial))
                result=subprocess.run([sys.executable,str(h.ROOT/'runner.py'),'review-packet',str(root/arm),
                    '--inventory',str(control),'--output',str(output)],capture_output=True,text=True,timeout=10)
                self.assertEqual(result.returncode,expected,result.stdout+result.stderr)
                zipped=output.with_suffix('.zip')
                archived=subprocess.run([sys.executable,str(h.ROOT/'runner.py'),'review-archive',str(root/arm),
                    '--inventory',str(control),'--output',str(zipped)],capture_output=True,text=True,timeout=10)
                self.assertEqual(archived.returncode,expected,archived.stdout+archived.stderr)
                if expected == 0:
                    receipt=json.loads(archived.stdout)
                    self.assertEqual(receipt['archive_sha256'],h.digest(zipped.read_bytes()))
                    self.assertNotIn('reviewer_id',receipt)
                    with zipfile.ZipFile(zipped) as archive:
                        self.assertEqual(archive.namelist(),sorted(files))
                        self.assertEqual(archive.comment,b'')
                        for entry in archive.infolist():
                            self.assertEqual(entry.date_time,(1980,1,1,0,0,0))
                            self.assertEqual(entry.create_system,3)
                            self.assertEqual(entry.external_attr,0o100644 << 16)
                            self.assertEqual(entry.compress_type,zipfile.ZIP_STORED)
                            self.assertEqual((entry.extra,entry.comment),(b'',b''))
                            self.assertEqual(archive.read(entry.filename),files[entry.filename])
                    repeated=subprocess.run([sys.executable,str(h.ROOT/'runner.py'),'review-archive',str(root/arm),
                        '--inventory',str(control),'--output',str(zipped)],capture_output=True,text=True,timeout=10)
                    self.assertEqual(repeated.returncode,2)
                else:
                    self.assertFalse(zipped.exists())
                return output,json.loads(result.stdout)
            first,r1=cli('a',contract,0)
            second_contract=copy.deepcopy(contract);second_contract['reviewer_id']='2'*32
            for path in (root/'b/tree').rglob('*'):
                os.utime(path,(1000000000,1000000000))
            second,r2=cli('b',second_contract,0)
            self.assertEqual(first.with_suffix('.zip').read_bytes(),second.with_suffix('.zip').read_bytes())
            self.assertEqual(h.safe_files(first),h.safe_files(second))
            self.assertEqual(r1['packet_sha256'],r2['packet_sha256'])
            self.assertNotEqual(r1['reviewer_id'],r2['reviewer_id'])
            self.assertFalse(r1['human_blinding_proven'])
            for role in ('task','baseline','product','envelope','rubric'):
                bad=copy.deepcopy(contract);bad['files']={n:v for n,v in bad['files'].items() if v['role']!=role}
                cli('a',bad,2)
            bad=copy.deepcopy(contract);bad['files']['product/README.md']['role']='ambiguous';cli('a',bad,2)
            bad=copy.deepcopy(contract);bad['reviewer_id']='FAKE-ARM-A';cli('a',bad,2)
            baseline=root/'a/tree/baseline/app.py'
            baseline.write_bytes(b'changed baseline')
            bad=copy.deepcopy(contract);bad['files']['baseline/app.py']['sha256']=h.digest(baseline.read_bytes())
            cli('a',bad,2);baseline.write_bytes(files['baseline/app.py'])
            for name in ('task/disguised.txt','envelope/disguised.txt','rubric/disguised.txt','baseline/extra.txt','product/FAKE-ARM.txt'):
                extra=root/'a/tree'/name;extra.write_bytes(b'neutral bytes')
                bad=copy.deepcopy(contract);bad['files'][name]={'role':name.split('/')[0],'sha256':h.digest(b'neutral bytes')}
                cli('a',bad,2);extra.unlink()
            rubric=root/'a/tree/rubric/rubric.md'
            rubric.write_bytes(b'wrong rubric')
            bad=copy.deepcopy(contract);bad['files']['rubric/rubric.md']['sha256']=h.digest(rubric.read_bytes())
            cli('a',bad,2);rubric.write_bytes(files['rubric/rubric.md'])
            target=root/'a/tree/product/README.md'
            for token in contract['forbidden']:
                target.write_text(token)
                bad=copy.deepcopy(contract);bad['files']['product/README.md']['sha256']=h.digest(target.read_bytes())
                cli('a',bad,2)
            target.write_bytes(files['product/README.md'])
            target.write_bytes(b'wrong bytes');cli('a',contract,2)
            target.unlink();cli('a',contract,2)
            target.write_bytes(files['product/README.md'])
            (root/'a/tree/extra.txt').write_text('unexpected');cli('a',contract,2)


if __name__=='__main__': unittest.main()
