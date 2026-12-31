# Fcee Guard — Fly.io Hack-mas

Personal AI agent running on a Fly Sprite. It checks Fly apps through a
read-only Sprites gateway connector, so no Fly token sits inside the agent.
If nothing is running, it says plainly: all clear, nothing costing you.

Demo: https://francis-hackmas-agent-canol.sprites.app
JSON briefing: https://francis-hackmas-agent-canol.sprites.app/api

Run: set `SPRITES_GATEWAY_URL` and `FLY_ORG_SLUG` in your Sprite
environment (never commit real values), then `python3 agent.py` (port 8080).

Built by Eze Francis Chika for Fly.io Hack-mas.
