import os, subprocess, sys

PROJECTS = {
    "01_sd_lora": "Fine-tune Stable Diffusion XL LoRA",
    "02_llm_qlora": "Fine-tune LLM 7B-13B (QLoRA)",
    "03_yolov8": "YOLOv8 Custom Object Detection Trainer",
    "04_musicgen": "MusicGen Fine-tune / Inference Engine",
    "05_whisper": "Whisper Large-v3 Fine-tune (Speech-to-Text)",
    "06_sam_finetune": "Segment Anything Model (SAM) Fine-tune",
    "07_rl_gym": "Stable-Baselines3 RL Agents (Gymnasium)",
    "08_nerf_3d": "3D NeRF / Gaussian Splatting Trainer",
    "09_anomaly_detector": "Industrial Anomaly Detection (PatchCore)",
    "10_timeseries": "Time-Series Forecasting (Temporal Fusion Transformer)",
}

for d, desc in PROJECTS.items():
    os.makedirs(d, exist_ok=True)
    with open(f"{d}/README.md", "w") as f:
        f.write(f"# {d}: {desc}\n\nStatus: scaffolded\n\n")
    print(f"[+] {d}: {desc}")

print(f"\nTotal projects scaffolded: {len(PROJECTS)}")
