import os
import pygame

# Initialize pygame mixer
pygame.mixer.init()

SOUND_FOLDER = "sounds"

SOUNDS = {
    "1": ("Your Name", "your_name.mp3"),
    "2": ("Cat Sound", "cat.mp3"),
    "3": ("Dog Sound", "dog.mp3"),
    "4": ("Welcome Sound", "welcome.mp3"),
    "5": ("Alarm Sound", "alarm.mp3"),
}


def play_sound(filename):
    filepath = os.path.join(SOUND_FOLDER, filename)

    if not os.path.exists(filepath):
        print(f"\n❌ File not found: {filepath}")
        return

    try:
        pygame.mixer.music.load(filepath)
        pygame.mixer.music.play()

        print("\n▶ Playing...")

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        print("✔ Playback completed.\n")

    except Exception as e:
        print(f"\nError: {e}")


def display_menu():
    print("\n" + "=" * 45)
    print("   PYTHON AUDIO PLAYBACK SYSTEM")
    print("=" * 45)

    for key, (title, _) in SOUNDS.items():
        print(f"{key}. {title}")

    print("6. Exit")
    print("=" * 45)


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using Python Audio Playback System.")
            break

        elif choice in SOUNDS:
            sound_name, filename = SOUNDS[choice]
            print(f"\nSelected: {sound_name}")
            play_sound(filename)

        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()