from TTS.api import TTS
import os
import torch
import sys
from TTS.utils.synthesizer import Synthesizer

def change_voice(rootdir, wavfilename, speaker_id, timbre_id, emotion, model, logger):
    
    # hard-coded a.t.m.
    # converter = "voice_conversion_models/multilingual/multi-dataset/openvoice_v2"
	# try the locally available model and don't download over and over again
    model_dir = rootdir + "/OpenVoice/checkpoints_v2/converter"
    ov_checkpoint = model_dir + "/checkpoint.pth"
    ov_config = model_dir + "/config.json"
    have_cuda = torch.cuda.is_available()

    logger.debug("Try to load local model from path: " + model_dir)

    # this is unlikely to work < coqui release 0.28
    converter = Synthesizer(
        vc_checkpoint=ov_checkpoint,
        vc_config=ov_config,
        use_cuda=have_cuda)
	
    device="cuda:0" if have_cuda else "cpu"
    
    tts = TTS().to(device)
    tts.voice_converter = converter

    # handle all special cases for emotions
    if timbre_id == "multi_2025_02_11":
    	timbre_id = "hanaroza"
    if timbre_id == "michal_multi_2025_02_20":
    	timbre_id = "michal"
    if timbre_id == "arnd_multi_2025_02_21":
    	timbre_id = "arnd"
    if timbre_id == "katka_2025_07":
    	timbre_id = "katka"

    reference_speaker = rootdir + "/" + timbre_id + "/" + timbre_id + "_" + emotion + ".wav"

    save_path = wavfilename + ".changed.wav"

    tts.voice_conversion_to_file(
        source_wav=wavfilename,
        target_wav=reference_speaker,
        speaker="MyChangedSpeaker",
        file_path=save_path
    )

    torch.cuda.empty_cache()
    
    logger.debug("overwriting original file: mv " + save_path + " " + wavfilename)
    
    os.rename(save_path, wavfilename)
    
    return

