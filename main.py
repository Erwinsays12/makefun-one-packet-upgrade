#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade is a chef's finish, not another topping: mount the broth
with cold butter over dashi, so the soup turns glossy and coats the
spoon the way a restaurant bowl does.
"""

from pathlib import Path

SENTENCE = (
    "Finish the noodles in a splash of dashi and a knob of cold butter, "
    "swirling until the broth turns glossy enough to coat the spoon."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
