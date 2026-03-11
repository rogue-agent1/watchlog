#!/usr/bin/env python3
"""watchlog - Watch log file with highlights. Zero deps."""
import sys,re,time
COLORS={'ERROR':'\033[31m','WARN':'\033[33m','INFO':'\033[32m','DEBUG':'\033[36m'}
def main():
    if len(sys.argv)<2:print('Usage: watchlog.py <file> [--level LEVEL]');sys.exit(1)
    fn=sys.argv[1];min_level=sys.argv[sys.argv.index('--level')+1].upper() if '--level' in sys.argv else None
    levels=['DEBUG','INFO','WARN','ERROR']
    with open(fn) as f:
        f.seek(0,2)
        try:
            while True:
                line=f.readline()
                if line:
                    for lvl,color in COLORS.items():
                        if lvl in line.upper():
                            if min_level and levels.index(lvl)<levels.index(min_level):break
                            print(f'{color}{line.rstrip()}\033[0m');break
                    else:print(line.rstrip())
                else:time.sleep(0.5)
        except KeyboardInterrupt:pass
if __name__=='__main__':main()
