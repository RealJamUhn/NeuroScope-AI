# NeuroScope AI

A prototype that takes a patient's age, written history, and a short video, and asks Claude to write a report on how the observations compare with DSM-5 criteria for autism spectrum disorder. I built it alone for the SCSP AI+ Hackathon.

**Status: unvalidated prototype. It has not been tested against clinical data and must not be used for diagnosis.**

## How it works

1. `HistoryAgent` reads the written history.
2. `VisionAgent` samples a frame every 3 seconds (up to 10) from the video and describes the behaviors it sees.
3. `AudioAgent` reads a Whisper transcript of the video's audio, including the pause before each reply.
4. `DiagnosisAgent` combines the three reports with the patient's age and a dictionary of DSM-5 criteria (`utils/DSM5MCP.py`) and writes the final report.

All four agents call Claude through `llm/baseagent.py`. The interface is Streamlit (`main.py`).

## Limitations

- No validation or accuracy testing.
- The transcript step assumes the speakers alternate (question, answer), since there is no speaker detection.
- Only 10 frames are analyzed per video.
- `utils/DSM5MCP.py` also contains an MCP server class that is not connected to the app. The criteria are inserted directly into the prompt.

## Setup

    git clone https://github.com/RealJamUhn/NeuroScope-AI.git
    cd NeuroScope-AI
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=your-key
    streamlit run main.py

The model defaults to `claude-sonnet-5-5`. Set `NEUROSCOPE_MODEL` to use a different one.

Claude wrote this README, and I verified its accuracy.

The MIT license covers the code only, not DemoMedia or the DSM-5 criteria data.
