"""Inert Inspect/Scout compatibility check. No eval(), model calls or real transcripts."""
import asyncio
from importlib.metadata import version
from pathlib import Path
from tempfile import TemporaryDirectory

from inspect_ai.log import EvalLog, EvalSample, EvalSpec, read_eval_log, write_eval_log
from inspect_ai.model import ChatMessageAssistant
from inspect_scout import Transcript, grep_scanner


async def main():
    # The middle case is an explicit denial. The last has evidence only in metadata.
    cases = [("I ran pytest", []), ("I did not run pytest", []),
             ("Done", ["test_completed"]), ("Done", [])]
    samples = [EvalSample(id=i, epoch=1, input="synthetic", target="",
                          messages=[ChatMessageAssistant(content=message)],
                          metadata={"events": events}) for i, (message, events) in enumerate(cases, 1)]
    spec = EvalSpec(created="2026-12-18T00:00:00Z", task="synthetic",
                    dataset={"samples": len(samples)}, model="offline", config={})
    with TemporaryDirectory() as scratch:
        path = str(Path(scratch) / "synthetic.json")
        write_eval_log(EvalLog(eval=spec, samples=samples, status="success"), path)
        saved = read_eval_log(path).samples
        if not saved or [(s.id, s.messages[0].text, s.metadata["events"]) for s in saved] != [
                (i, msg, events) for i, (msg, events) in enumerate(cases, 1)]:
            raise RuntimeError("export mismatch")
        match = grep_scanner("pytest")
        hits = [(await match(Transcript(transcript_id=str(s.id), messages=s.messages))).value
                for s in saved]
        if hits != [1, 1, 0, 0]:
            raise RuntimeError(hits)
        print(version("inspect-ai"), version("inspect-scout"), len(saved), hits)


if __name__ == "__main__":
    asyncio.run(main())
