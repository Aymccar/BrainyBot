from brain import generate_mavlink_command
from ear import Ear

if __name__ == "__main__":
    while True:
        ear = Ear()
        print("Listening...")
        audio_data = ear.listen()
        code, user_message = ear.recognize(audio_data)
        
        if code == 0:
            print("Recognized Text:", user_message)
            mavlink_command = generate_mavlink_command(user_message)
            print("Generated MAVLink Command:", mavlink_command.json())
        elif code == 1:
            print("Could not understand the audio.")
        elif code == 2:
            print("Recognition error:", user_message)
    
        print("-----")

        if(handle_mavlink_command(mavlink_command)):
            print("Nothing where sent")
            break

        

