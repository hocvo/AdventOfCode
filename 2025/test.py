import util
import time
lines = util.parse('d11.txt')


def find_path(rack, res, from_, to, track, seen):
    if to in rack[from_]:
        res.add(track)
        return
    if from_ in seen:
        res.add(track+seen[from_])
        return
    for out in rack[from_]:
        if out in track:
            continue
        copy_track = tuple(track) + tuple([out])
        find_path(rack, res, out, to, copy_track,seen)

def part1():
    rack = {}
    for line in lines:
        key, out = line.split(':')
        outs = out.strip().split()
        rack[key] = set(outs)
    res = set()
    find_path(rack, res, 'svr', 'out', [], {})
    print(len(res))
    dac_ftf_count = 0
    for result in res:
        path = set(result)
        if 'dac' in path and 'fft' in path:
            dac_ftf_count += 1
    print(dac_ftf_count)
start = time.time()
part1()
# part2()
stop = time.time()
print('Finish in:',(stop-start),'s')