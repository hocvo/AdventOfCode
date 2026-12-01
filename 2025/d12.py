
import util
import time
lines = util.parse('test.txt')
d12 = [['##.','.##','..#'],['###','.#.','###'],['#..','##.','###'],['###','##.','.##'],['###','###','#..'],['#.#','#.#','###']]
test = [['###','##.','##.'],['###','##.','.##'],['.##','###','##.'],['##.','###','##.'],['###','#..','###'],['###','.#.','###']]

def part1():
    for line in lines:
        print('wtf')

start = time.time()
part1()
stop = time.time()
print('Finish in:',(stop-start),'s')