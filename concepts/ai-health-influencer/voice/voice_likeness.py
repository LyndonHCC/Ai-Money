# python3 voice_likeness.py REFERENCE.wav TAKE... (0-1, higher = closer; pip install resemblyzer 'setuptools<80')
import sys,numpy as np
import torch,functools;torch.load=functools.partial(torch.load,weights_only=False)
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False);r=e.embed_utterance(preprocess_wav(sys.argv.pop(1)))
for f in sys.argv[1:]:print(f,round(float(r@e.embed_utterance(preprocess_wav(f))),3))
