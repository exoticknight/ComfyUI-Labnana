"""Check both new models' 1K ratios against the no-charge estimate endpoint."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from labnana_api import ASPECT_RATIOS, MODELS, LabnanaClient, LabnanaError

NEW_MODELS = ("gpt-image-2.6", "seedream-5-5")


def main() -> int:
    try:
        client = LabnanaClient(max_retries=0)
    except LabnanaError as exc:
        print(exc, file=sys.stderr)
        return 1

    mismatches = 0
    for model in NEW_MODELS:
        spec = MODELS[model]
        for ratio in ASPECT_RATIOS:
            expected = ratio in spec["aspect_ratios"]
            # Send each ratio directly so local validation cannot mask a server rejection.
            try:
                data = client.estimate_credits({
                    "provider": spec["provider"],
                    "model": model,
                    "prompt": "A blue glass vase on a white table.",
                    "imageConfig": {"imageSize": "1K", "aspectRatio": ratio},
                })
            except LabnanaError as exc:
                print(f"{model} {ratio}: {exc}", file=sys.stderr)
                if ratio == "1:1" or exc.code not in (26019, 29003):
                    return 1
                mismatches += expected
                continue

            fields = ("model", "aspectRatio", "credits", "canGenerate", "warnings")
            print(f"{model} {ratio}: " + json.dumps({key: data.get(key) for key in fields}))
            matches = data.get("model") == model and data.get("aspectRatio") == ratio
            credits = data.get("credits")
            mismatches += not (expected and matches and type(credits) in (int, float))

    print(f"Estimate check: {mismatches} mismatches with local 1K ratio rules.")
    return int(bool(mismatches))


if __name__ == "__main__":
    raise SystemExit(main())
