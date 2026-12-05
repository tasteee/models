# Leaning Dead Pines

Six original static models from the [Spooky and Dead Trees checklist](../docs/greenery-library.md): slight lean A/B, heavy lean A/B, and fallen against another tree A/B. All GLBs use meters, +Y up, +Z forward, and the dead pine’s base as the common origin.

Each fallen arrangement includes two editable mesh nodes: the dead pine and the standing tree that catches it. The height reported in the catalog includes both trees. The spooky trees sidecar extension also records the leaning stem’s length, its nominal centerline lean and the sampled bearing location. The assemblies do not simulate falling or tree failure.

Standing models suggest a simple basal collider, not branch collision. Fallen pairs have no collider suggestion, so an invisible full-size box cannot block the visual spaces between branches.
