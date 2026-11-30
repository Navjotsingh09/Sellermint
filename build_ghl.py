"""Usage: python3 build_ghl.py <image-base-url>
Writes ghl-code.html: the block to paste into a GoHighLevel 'Custom JS/HTML' element.
<image-base-url> is the folder URL where the images/ files are hosted (e.g. your GHL Media URLs share one prefix)."""
import sys, re, pathlib
base = sys.argv[1].rstrip('/') + '/' if len(sys.argv) > 1 else 'images/'
here = pathlib.Path(__file__).parent
s = (here/'index.html').read_text()
block = s.split('<!--SM-START-->')[1].split('<!--SM-END-->')[0]
block = re.sub(r"images/([a-z0-9-]+\.webp)", lambda m: base + m.group(1), block)
(here/'ghl-code.html').write_text(block.strip()+'\n')
print('wrote ghl-code.html with image base', base)
