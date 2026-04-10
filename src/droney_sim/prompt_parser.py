from .models import WorldConfig

_TERRAINS = {"rural", "urban", "industrial", "coastal", "mountain"}
_WEATHER = {"clear", "snowing", "rainy", "foggy", "windy", "sandy"}
_BIOMES = {"temperate", "desert", "tundra", "forest"}


def parse_world_prompt(prompt: str, size_m: int = 500, seed: int = 42) -> WorldConfig:
    tokens = {tok.strip(" ,.").lower() for tok in prompt.split()}
    terrain = next((x for x in _TERRAINS if x in tokens), "rural")
    weather = next((x for x in _WEATHER if x in tokens), "clear")
    biome = next((x for x in _BIOMES if x in tokens), "temperate")

    if weather == "sandy":
        biome = "desert"

    return WorldConfig(terrain=terrain, weather=weather, biome=biome, size_m=size_m, seed=seed)
