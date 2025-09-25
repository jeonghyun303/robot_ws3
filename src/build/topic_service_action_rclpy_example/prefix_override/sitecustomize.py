import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/mm/robot_ws/src/install/topic_service_action_rclpy_example'
