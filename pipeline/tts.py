"""Text-to-speech providers. Pick one in voice-config.json, or with the VOICE_PROVIDER / VOICE env vars.

- kokoro      free, runs offline (default). Voice ids: af_heart, af_nicole, af_bella, bf_emma, af_sky, ...
- elevenlabs  paid, most natural. Needs the ELEVENLABS_API_KEY environment variable (keep it secret:
              a GitHub Actions secret or your shell, never in this repo). Voice = an ElevenLabs voice id.
"""
import json, os, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_cfg = json.load(open(os.path.join(HERE, 'voice-config.json')))
PROVIDER = os.environ.get('VOICE_PROVIDER') or _cfg['provider']
_pc = _cfg[PROVIDER]
VOICE = os.environ.get('VOICE') or _pc['voice']
SPEED = float(os.environ.get('VOICE_SPEED') or _pc.get('speed', 1.0))
_kokoro = None


def speak(text):
    """Return (int16 numpy array, sample_rate) for one line of narration."""
    if PROVIDER == 'kokoro':
        global _kokoro
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            _kokoro = Kokoro(os.path.join(HERE, 'models', 'kokoro-v1.0.onnx'),
                             os.path.join(HERE, 'models', 'voices-v1.0.bin'))
        lang = 'en-gb' if VOICE.startswith('b') else 'en-us'
        a, sr = _kokoro.create(text, voice=VOICE, speed=SPEED, lang=lang)
        return (np.clip(a, -1, 1) * 32767).astype(np.int16), sr
    if PROVIDER == 'elevenlabs':
        key = os.environ.get('ELEVENLABS_API_KEY')
        if not key:
            raise SystemExit('ELEVENLABS_API_KEY is not set')
        body = json.dumps({'text': text, 'model_id': _pc.get('model', 'eleven_multilingual_v2'),
                           'voice_settings': {'stability': _pc.get('stability', 0.6),
                                              'similarity_boost': 0.8, 'speed': SPEED}}).encode()
        req = urllib.request.Request(
            f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=pcm_24000',
            data=body, headers={'xi-api-key': key, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req) as r:
            return np.frombuffer(r.read(), dtype=np.int16), 24000
    raise SystemExit(f'Unknown voice provider: {PROVIDER}')
