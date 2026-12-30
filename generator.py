import os


def generate(prompt, **options):
    prompt = prompt.strip()
    if not prompt:
        raise ValueError("Enter a prompt.")
    token = os.getenv("HF_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Set HF_TOKEN before generating an image.")
    from huggingface_hub import InferenceClient

    client = InferenceClient(token=token, timeout=120)
    return client.text_to_image(
        prompt, model="stabilityai/stable-diffusion-xl-base-1.0", **options
    )
