#!/bin/bash
# Gorev 4: ROS 2 Lyrical talker / listener
source /opt/ros/lyrical/setup.bash

ros2 run demo_nodes_py talker &
ros2 run demo_nodes_py listener &
sleep 5

echo; echo "===== ps: iki ayri surec ====="
ps -o pid,ppid,stat,cmd -C python3 | grep -E "PID|talker|listener"
echo

sleep 5
echo "===== kapatiliyor (SIGINT) ====="
pkill -INT -f "demo_nodes_py/talker"
pkill -INT -f "demo_nodes_py/listener"
wait
