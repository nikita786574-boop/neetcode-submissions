class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleets = 0
        last_time = 0
        pos_speed = sorted(zip(position, speed), key=lambda x: -x[0])
        n = len(position)
        time = []
        for pos, speed in pos_speed:
            time.append((target-pos) / speed)
        pst = zip([x[0] for x in pos_speed], [x[1] for x in pos_speed], time)
        for car in pst:
            if car[2] > last_time:
                fleets += 1
                last_time = car[2]
        return fleets


    