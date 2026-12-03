import rclpy
from rclpy.node import Node
from smartyard_gayeon0501_interfaces.srv import SetLoad


class SetLoadClient(Node):

    def __init__(self):
        super().__init__('set_load_client')
        self.client = self.create_client(
            SetLoad, '/smart_yard/set_load'
        )

    def send_request(self):
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for AGV service...')

        request = SetLoad.Request()
        request.load_count = 3

        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            self.get_logger().info(future.result().message)
        else:
            self.get_logger().error('Service call failed')


def main(args=None):
    rclpy.init(args=args)
    node = SetLoadClient()

    try:
        node.send_request()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
