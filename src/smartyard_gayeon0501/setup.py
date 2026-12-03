from setuptools import find_packages, setup

package_name = 'smartyard_gayeon0501'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='KimGayeon',
    maintainer_email='rkdusrla0501@gmail.com',
    description='Smart Yard AGV Control System',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'agv_controller = smartyard_gayeon0501.agv_controller:main',
            'yard_monitor = smartyard_gayeon0501.yard_monitor:main',
            'set_load_client = smartyard_gayeon0501.set_load_client:main',
            'transport_client = smartyard_gayeon0501.transport_client:main',
        ],
    },
)
