# Archive

Planning notes and earlier work from the hackathon. Nothing here is needed to run GridGuardian.

These files are kept as they were written, so some describe plans that were not built or call simulated parts real. For what the app really does, read [What is real and what is not](../README.md#what-is-real-and-what-is-not).

| Path | Content |
|---|---|
| `Resources/` | The two challenge PDFs, notes on the E.ON challenge, build ideas, the 24-hour plan, agent prompts and pitch notes |
| `obsidian-vault-energy-hack/` | Product, architecture and pitch notes |
| `gridguardian_legacy_control_room/` | Edits and added files for an earlier prototype, based on another project (see below) |
| `upstream-clones.txt` | Addresses and exact versions of the open-source projects used as references |

The two PDFs in `Resources/` were written by the hackathon organisers, and one includes slides from Enerparc. They belong to their authors and are not covered by any licence for this project.

## The earlier control room

This prototype is an edited copy of [Opengrid_env](https://github.com/krishnagoyal099/Opengrid_env) by Krishna Goyal, used under the [MIT licence](gridguardian_legacy_control_room/LICENSE). The simulator, the training code and the blog post are that author's work.

`legacy-edits.patch` holds only the changes. They mostly replace names, including "Karnataka" with "E.ON Grid". The grid in it is still the Karnataka grid from the original project, not a real E.ON grid.

To rebuild it, run this from the root of this repository:

```bash
git clone https://github.com/krishnagoyal099/Opengrid_env.git ../legacy-control-room
git -C ../legacy-control-room checkout 7b306cb7a817ec85d511703d55e2c543f7fe8399
git -C ../legacy-control-room apply "$PWD/archive/gridguardian_legacy_control_room/legacy-edits.patch"
cp archive/gridguardian_legacy_control_room/{Dockerfile.local,agents_sdk_grid_rescue.py,docker-compose.yml,requirements-agents.txt} ../legacy-control-room/
```
