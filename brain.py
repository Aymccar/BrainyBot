from pydantic import BaseModel, conint, confloat
from typing import Optional, List, Union
import instructor

class MAVLINK_DO_SET_SERVO(BaseModel):
    """
    MAVLINK_DO_SET_SERVO represents a servo command to set PWM. PWM values are between 0 and 1. Pin map : 
    Pin | function
    1   | Motor 1
    2   | Motor 2
    3   | Motor 3
    4   | Motor 4
    5   | Motor 5
    6   | Motor 6
    7   | Motor 7
    8   | Motor 8
    13  | Light 1
    14  | Light 2
    """
    servo_number: conint(ge=1, le=16)
    pwm: confloat(ge=0, le=1) 

class MAVLINK_NAMED_VALUE_FLOAT(BaseModel):
    """
    MAVLINK_NAMED_VALUE_FLOAT represents a generic named float value. 
    Name can be in the list [PilotGain, CamTilt, CamPan]
    """
    name: str
    value: confloat(ge=0, le=10000)  

class MAVLINK_ALL_FUNCTIONS(BaseModel):
    """
    A generic class for all MAVLink command structure
    """
    command: str
    servo: Optional[MAVLINK_DO_SET_SERVO] = None
    named_value: Optional[List[MAVLINK_NAMED_VALUE_FLOAT]] = None

client = instructor.from_provider("ollama/mistral")

ClassL = [MAVLINK_DO_SET_SERVO, MAVLINK_NAMED_VALUE_FLOAT]

def generate_mavlink_command(user_message: str) -> MAVLINK_ALL_FUNCTIONS:
    doc_strings = "\n".join([cls.__doc__ for cls in ClassL])
    
    response = client.chat.completions.create(
        response_model=MAVLINK_ALL_FUNCTIONS,
        messages=[
            {"role": "system", "content": (
                "You are a MAVLink command assistant.\n"
                "Your name is Zebulon\n"
                "Functions documentation:\n"
                f"{doc_strings}\n"
                "Convert user instructions into structured MAVLINK_ALL_FUNCTIONS objects."
                "Respond ONLY with JSON matching the MAVLINK_ALL_FUNCTIONS schema. Some fields can be empty"
            )},
            {"role": "user", "content": user_message},
        ],
    )
    
    return response

if __name__ == "__main__":
    # Example 1: Lights command
    user_message = "Hey Zebulon, allume la premiere lampe à la moitie de sa puissance."
    cmd_lights = generate_mavlink_command(user_message)
    print("Lights command:", cmd_lights)

    # Example 2: Servo command
    user_message2 = "Zebulon, passe le gain a 30%."
    cmd_servo = generate_mavlink_command(user_message2)
    print("Servo command:", cmd_servo)

