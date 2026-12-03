import time

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, GoalResponse, CancelResponse

from smartyard_gayeon0501_interfaces.msg import AGVStatus
from smartyard_gayeon0501_interfaces.srv import SetLoad
from smartyard_gayeon0501_interfaces.action import Transport


class AGVController(Node):

    def __init__(self):
        super().__init__('agv_controller')

        self.agv_id = 'AGV_GAYEON'
        self.position_x = 0.0
        self.position_y = 0.0
        self.status = 'IDLE'
        self.load_count = 5
        self.destination = 'NONE'

        self.publisher = self.create_publisher(
            AGVStatus, '/smart_yard/agv_status', 10
        )

        self.timer = self.create_timer(1.0, self.publish_status)

        self.service = self.create_service(
            SetLoad, '/smart_yard/set_load', self.set_load_callback
        )

        self.action_server = ActionServer(
            self,
            Transport,
            '/smart_yard/transport',
            execute_callback=self.execute_transport,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback
        )

        self.get_logger().info('Smart Yard AGV Controller Started!')

    def publish_status(self):
        msg = AGVStatus()
        msg.agv_id = self.agv_id
        msg.position_x = self.position_x
        msg.position_y = self.position_y
        msg.status = self.status
        msg.load_count = self.load_count
        msg.destination = self.destination

        self.publisher.publish(msg)

    def set_load_callback(self, request, response):
        if 0 <= request.load_count <= 10:
            self.load_count = request.load_count
            response.success = True
            response.message = f'Load count changed to {self.load_count}'
        else:
            response.success = False
            response.message = 'Load count must be between 0 and 10'

        self.get_logger().info(response.message)
        self.publish_status()
        return response

    def goal_callback(self, goal_request):
        if goal_request.destination in ['A', 'B', 'C']:
            self.get_logger().info(
                f'Transport goal accepted: {goal_request.destination}'
            )
            return GoalResponse.ACCEPT
        return GoalResponse.REJECT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Transport cancel requested')
        return CancelResponse.ACCEPT

    def execute_transport(self, goal_handle):
        request = goal_handle.request
        self.destination = request.destination
        self.load_count = request.load_count
        self.status = 'MOVING'

        feedback_msg = Transport.Feedback()

        self.get_logger().info(
            f'Transport started: destination {self.destination}'
        )

        for progress in range(10, 101, 10):
            if goal_handle.is_cancel_requested:
                self.status = 'IDLE'
                goal_handle.canceled()
                result = Transport.Result()
                result.success = False
                result.message = 'Transport canceled'
                self.publish_status()
                return result

            feedback_msg.current_status = 'MOVING'
            feedback_msg.progress = float(progress)
            goal_handle.publish_feedback(feedback_msg)

            self.get_logger().info(f'Transport progress: {progress}%')
            self.publish_status()
            time.sleep(1)

        positions = {
            'A': (10.0, 0.0),
            'B': (20.0, 0.0),
            'C': (30.0, 0.0)
        }

        self.position_x, self.position_y = positions[self.destination]
        self.status = 'IDLE'

        goal_handle.succeed()

        result = Transport.Result()
        result.success = True
        result.message = f'Transport completed at {self.destination}'

        self.publish_status()
        self.get_logger().info(result.message)

        return result


def main(args=None):
    rclpy.init(args=args)
    node = AGVController()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
