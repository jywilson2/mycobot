from setuptools import find_packages, setup
import os
from glob import glob

package_name = "mycobot_sim2real"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="mycobot",
    maintainer_email="user@example.com",
    description="Sim-to-real policy node and joint command publisher for myCobot 280",
    license="BSD-3-Clause",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "policy_node = mycobot_sim2real.policy_node:main",
            "joint_command_publisher = mycobot_sim2real.joint_command_publisher:main",
        ],
    },
)
