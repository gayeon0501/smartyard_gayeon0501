import rclpy
from rclpy.node import Node

from smartyard_gayeon0501_interfaces.msg import AGVStatus


class YardMonitor(Node):

    def __init__(self):
        super().__init__('yard_monitor')

        self.subscription = self.create_subscription(
            AGVStatus,
            '/smart_yard/agv_status',
            self.status_callback,
            10
        )

        self.get_logger().info('Smart Yard Monitor Started!')

    def status_callback(self, msg):
        self.get_logger().info(
            f'AGV: {msg.agv_id} | '
            f'Position: ({msg.position_x}, {msg.position_y}) | '
            f'Status: {msg.status} | '
            f'Load: {msg.load_count} | '
            f'Destination: {msg.destination}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = YardMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
