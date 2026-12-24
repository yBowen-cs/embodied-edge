# embodied-edge
**03 / Later** · Robot navigation under an inference latency budget

How much perception delay can a simulated robot tolerate before it misses its target? Begin with repeatable movement and add one source of uncertainty at a time.

## Offline world
Use Python 3.10+ from this folder. No hardware or ROS installation needed.

```sh
python demo.py
python -m unittest discover -s tests -v
```

The script replays eight moves from S to G. # marks an obstacle and * marks the path. Rows increase downward, columns to the right. A blocked move leaves the robot in place. The current route is hand-written.

## First Codex prompt

> Run the demo and tests. Help me replace the fixed route with breadth-first search, one function at a time. Test a blocked goal and a changed map before trying vision or ROS.

## Milestones

1. **Planning.** Parameterize the world and add a shortest-path planner. Test an unreachable goal and start equal to goal. Keep the original route as a regression case.
2. **Perception.** Feed synthetic observations to a target detector. Keep ground truth separate from controller inputs. Log success rate and path length under noise.
3. **Latency.** Introduce delayed observations using a queue. Use the timestamp methodology from inference-lab to measure the actual perception model. LLM token speed alone cannot predict sensor latency.
4. **Integration.** Compare a software projection against the tensorcore-rtl reference for a matching quantized layer. Measure end-to-end task outcomes alongside kernel speed. Extend to a simulator such as Gazebo if helpful.

First release goal: a replayable demo, a seeded test set, and a plot of success rate versus perception delay.
