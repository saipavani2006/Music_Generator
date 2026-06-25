from audiocraft.models import MusicGen # type: ignore

model=MusicGen.get_pretrained("small")
model.set_generation_params(
duration=10
)

wav=model.generate([
"happy travel music"
])