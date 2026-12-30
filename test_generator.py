import unittest
from unittest.mock import patch, Mock
from generator import generate


class GeneratorTests(unittest.TestCase):
    def test_blank_prompt(self):
        with self.assertRaises(ValueError):
            generate("  ")

    @patch.dict("os.environ", {}, clear=True)
    def test_missing_token(self):
        with self.assertRaises(RuntimeError):
            generate("a lighthouse")

    @patch.dict("os.environ", {"HF_TOKEN": "dummy"})
    def test_request(self):
        hub = Mock()
        with patch.dict("sys.modules", {"huggingface_hub": hub}):
            result = generate("  lighthouse ", guidance_scale=7)
        call = hub.InferenceClient.return_value.text_to_image
        call.assert_called_once_with("lighthouse", model="stabilityai/stable-diffusion-xl-base-1.0", guidance_scale=7)
        self.assertIs(result, call.return_value)
