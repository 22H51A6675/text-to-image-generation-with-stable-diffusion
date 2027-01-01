# Text to Image Generation with Stable Diffusion

Generate PNG images from text with Stable Diffusion XL. Choose a Colab GPU or hosted inference.

## Sample Outputs

| White tiger in a snowy forest | Hyderabad after dark |
| :---: | :---: |
| ![White tiger walking through sunlit snow](samples/white-tiger.webp) | ![Charminar-inspired tower above a neon-lit street](samples/hyderabad.webp) |

Both images were generated in Colab with SDXL at 1024 × 1024, using 30 denoising steps and a guidance scale of 7.5.

## Interactive Google Colab notebook

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/22H51A6675/text-to-image-generation-with-stable-diffusion/blob/main/notebooks/SDXL.ipynb)

1. Select a GPU runtime (tested with a Tesla T4) and run all cells in order.
2. Try the white tiger prompt or enter your own. Adjust the negative prompt, steps, guidance and square resolution (512, 768 or 1024).
3. Click **Generate Image** and then **Download Image** before generating another image or disconnecting.

The [notebook](notebooks/SDXL.ipynb) downloads model weights to the runtime and runs inference there. It needs no hosted inference credits. GPU availability varies. The first download is several GB.

## Hosted inference apps

Streamlit and Tkinter use the same Hugging Face client in `generator.py`. They require an inference token and available provider credits.

## Windows setup

Install Python 3.11 or 3.12 with Tk support. From the project directory, run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:HF_TOKEN = (Get-Credential -UserName 'hf' -Message 'Enter your Hugging Face token in the password field').GetNetworkCredential().Password
```

Use a [Hugging Face token](https://huggingface.co/settings/tokens) with inference access. Keep it out of source control. Prompts go to a remote provider. Model availability, quotas and pricing depend on your account and provider.

## Generate an image

Run one command in the same terminal.

| Interface | Command | Output |
| --- | --- | --- |
| Web | `.\.venv\Scripts\python.exe -m streamlit run app.py` | Download the PNG from the browser |
| Desktop | `.\.venv\Scripts\python.exe tk_app.py` | Save to `generated_image.png` in the working directory, replacing any previous file |

Try “A paper lighthouse on a tiny island at sunrise, watercolor illustration”. The desktop app requests 30 inference steps and guidance scale 7. Its preview is 512 × 512 and the saved file retains the original resolution.

## Offline checks

Run `python -m unittest` to check input validation and inference arguments using a mock client. Live generation requires an internet connection and an available provider for `stabilityai/stable-diffusion-xl-base-1.0`.
