from pymavlink import mavutil
from brain import generate_mavlink_command, MAVLINK_DO_SET_SERVO

master = mavutil.mavlink_connection('udp:127.0.0.1:14550')
master.wait_heartbeat()
print("Heartbeat from system (system %u component %u)" % (master.target_system, master.target_component))

def send_servo_command(servo_number: int, pwm: float):
    """
    Sends a DO_SET_SERVO command.
    PWM is expected in normalized 0-1 range; convert to 1100-1900us for MAVLink.
    """
    pwm_value = int(1100 + pwm * 800)  
    master.mav.command_long_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_CMD_DO_SET_SERVO,
        0,
        servo_number,
        pwm_value,
        0,0,0,0,0
    )
    print(f"Sent servo {servo_number} PWM {pwm_value}")

def handle_mavlink_command(cmd):
    """
    Conditionally execute commands based on the generated MAVLink object.
    """
    if cmd.command.lower() == "set_servo" and cmd.servo:
        send_servo_command(cmd.servo.servo_number, cmd.servo.pwm)
        return 0
    elif cmd.command.lower() == "named_value" and cmd.named_value:
        print(f"Processing named value {nv.name}={nv.value}")
        # Extend this for vehicle-specific behavior
        return 0
    else:
        return 1

if __name__ == "__main__":
    while True:
        user_input = input("Enter command: ")
        cmd_obj = generate_mavlink_command(user_input)
        print("Generated MAVLink Object:", cmd_obj)
        handle_mavlink_command(cmd_obj)

