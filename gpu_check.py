import torch


def check_gpu():
    print("Checking system...")

    if torch.cuda.is_available():
        print("✅ SUCCESS: CUDA is available!")
        print(f"   Device Name: {torch.cuda.get_device_name(0)}")
        print("   We are ready to train on the GPU.")
    else:
        print("❌ WARNING: CUDA is not available.")
        print("   Training will default to CPU (slow).")


if __name__ == "__main__":
    check_gpu()
