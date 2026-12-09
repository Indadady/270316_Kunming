import os, re

base = r'C:\Users\이재명\270316_Kunming\_build'
parts = [open(os.path.join(base, 'part%d.html' % i), encoding='utf-8').read() for i in range(1, 5)]

p3 = parts[2].rstrip()
assert p3.endswith('</div>'), p3[-30:]
p3 = p3[:-len('</div>')].rstrip() + '\n'
marker = '<div id="print-area">'
assert p3.count(marker) == 1
p3 = p3.replace(marker, '</div>\n\n' + marker)
parts[2] = p3

html = '\n'.join(parts)
out = r'C:\Users\이재명\270316_Kunming\index.html'
open(out, 'w', encoding='utf-8').write(html)
print('written', len(html))

pattern = re.compile(r'만원|인승|15\+1|싱글차지|데포짓|2억|1인당|1인 |김원주|환율|약 ?\d+원|OO원|견적서|총원|객실수|좌석 수|인원 구성|예상 인원|원/|위안\(|¥|₩')
for n, line in enumerate(html.split('\n'), 1):
    for m in pattern.finditer(line):
        s = max(0, m.start() - 40)
        print(n, '|', line[s:m.end() + 40].strip())
