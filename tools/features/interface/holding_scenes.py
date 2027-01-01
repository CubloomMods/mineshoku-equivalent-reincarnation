"""The scene of every holding. `stage` 0 to 3 is how far the place has grown."""

from tools.features.interface.dead_end_parts import FRAMES as DEAD_END_FRAMES
from tools.features.interface.dead_end_scene import dead_end_story
from tools.features.interface.eris_parts import FRAMES as ERIS_FRAMES
from tools.features.interface.eris_scene import eris_story
from tools.features.interface.holding_scene import HoldingScene
from tools.features.interface.roxy_lessons_scene import roxy_lessons
from tools.features.interface.sylphie_parts import FRAMES as SYLPHIE_FRAMES
from tools.features.interface.sylphie_scene import sylphie_story
from tools.features.interface.water_ball_parts import FRAMES
from tools.features.interface.water_ball_scene import water_ball
from tools.features.interface.zanoba_parts import FRAMES as ZANOBA_FRAMES
from tools.features.interface.zanoba_scene import zanoba_story

# Each holding's scene, by the holding's id.
SCENES: dict[str, HoldingScene] = {
    # Three ticks a picture: loops of roughly five to seven seconds.
    'first_water_ball': HoldingScene(water_ball, FRAMES, 3),
    'roxy_lessons': HoldingScene(roxy_lessons, FRAMES, 3),
    'sylphie_tree': HoldingScene(sylphie_story, SYLPHIE_FRAMES, 3),
    'tutoring_eris': HoldingScene(eris_story, ERIS_FRAMES, 3),
    'dead_end': HoldingScene(dead_end_story, DEAD_END_FRAMES, 3),
    'zanoba_workshop': HoldingScene(zanoba_story, ZANOBA_FRAMES, 3),
}
