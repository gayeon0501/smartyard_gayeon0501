import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from smartyard_gayeon0501_interfaces.action import Transport


class TransportClient(Node):

    def __init__(self):
        super().__init__('transport_client')
        self.client = ActionClient(
            self, Transport, '/smart_yard/transport'
        )

    def send_goal(self):
        self.client.wait_for_server()

        goal = Transport.Goal()
        goal.destination = 'A'
        goal.load_count = 3

        self.get_logger().info('Sending transport goal...')
        future = self.client.send_goal_async(
            goal, feedback_callback=self.feedback_callback
        )
        rclpy.spin_until_future_complete(self, future)

        goal_handle = future.result()

        if not goal_handle or not goal_handle.accepted:
            self.get_logger().error('Transport goal rejected')
            return

        self.get_logger().info('Transport goal accepted')

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)

        result = result_future.result().result
        self.get_logger().info(result.message)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(
            f'Status: {feedback.current_status} | '
            f'Progress: {feedback.progress:.0f}%'
        )


def main(args=None):
    rclpy.init(args=args)
    node = TransportClient()

    try:
        node.send_goal()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
