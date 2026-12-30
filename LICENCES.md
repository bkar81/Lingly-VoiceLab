# Licences and credits

Lingly Voice Lab © BYK · All Rights Reserved. For permission requests: bkar.dev@gmail.com

The app code, test lines and page design are BYK's. Every audio clip in `audio/` was made ahead of time
with the free, open voice models below. Each model's licence allows its audio to be used in a free public app,
as long as the credits below are kept.

| Languages | Voice model | Model licence | Voice data |
|---|---|---|---|
| English, Hindi, French | [Kokoro-82M](https://github.com/hexgrad/kokoro) (voices af_heart, am_michael, bf_emma, bm_george, hf_alpha, hm_omega, ff_siwis), ONNX build by [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | Apache 2.0 | Apache 2.0 voice packs |
| Tamil, Telugu, Malayalam, Hindi | [AI4Bharat Indic-TTS](https://github.com/AI4Bharat/Indic-TTS) FastPitch + HiFi-GAN, female and male speakers | MIT | IIT Madras Indic TTS database. Royalty-free end-user licence; keep the copyright notice: "COPYRIGHT 2016 TTS Consortium, TDIL, Meity represented by Hema A Murthy & S Umesh, DEPARTMENT OF Computer Science and Engineering and Electrical Engineering, IIT Madras. ALL RIGHTS RESERVED" |
| English | [Piper](https://github.com/rhasspy/piper) en_GB-cori-high | MIT | LibriVox recordings, public domain |
| Hindi | Piper hi_IN-rohan-medium | MIT | IIT Madras Indic TTS database (Hindi male), royalty-free end-user licence |
| Malayalam | Piper ml_IN-meera-medium, ml_IN-arjun-medium | MIT | IIT Madras Indic TTS Malayalam corpus, royalty-free end-user licence |
| French | Piper fr_FR-siwis-medium | MIT | SIWIS French speech synthesis database, CC BY 4.0 |
| French | Piper fr_FR-upmc-medium (speakers Jessica and Pierre) | MIT | UPMC Pierre/Jessica data, CC BY-SA 4.0 |
| German | Piper de_DE-thorsten-high | MIT | Thorsten-Voice dataset, CC0 |
| German | Piper de_DE-kerstin-low | MIT | Kerstin dataset, CC0 |
| German | Piper de_DE-ramona-low | MIT | M-AILABS speech dataset (free-use licence from M-AILABS) |
| German | [Coqui TTS](https://github.com/coqui-ai/TTS) de/css10/vits-neon | BSD-3-Clause | CSS10 German (LibriVox, public domain) |

Tools used only to make the clips (not shipped in the app): espeak-ng (GPL-3.0) for phonemes, piper-tts (GPL-3.0),
coqui-tts (MPL-2.0), ffmpeg with LAME (LGPL).

Voices left out on purpose because their licence does not allow free public use or is unclear:
Piper en_US-ryan, en_US-hfc_female, hi_IN-pratham and hi_IN-priyamvada (CC BY-NC-SA), fr_FR-tom (AGPL),
Coqui XTTS (non-commercial licence), Meta MMS-TTS (CC BY-NC).
