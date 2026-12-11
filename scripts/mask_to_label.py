"""Copy a medial-wall mask of tpl-fsLR as a label GIFTI file.

The six masks (``desc-nomedialwall``) are the ``atlasroi`` files of HCPpipelines: one float32
DataArray (Intent NIFTI_INTENT_NONE or NIFTI_INTENT_NORMAL) holding 1.0 on the cortex and 0.0,
stored as -0.0, on the medial wall, and a label table with the single entry 0 "???". The
GIFTI 1.0 format (section 13.3, "Label File") stores labels under Intent NIFTI_INTENT_LABEL as
NIFTI_TYPE_INT32. This script rewrites the Intent and DataType attributes and the data (int32
1 on the cortex and 0 on the medial wall, with the same encoding and byte order), and replaces
the label table with 0 "medial wall" (white, alpha 0: transparent, as the old entry 0) and
1 "cortex" (white, alpha 1). Every other byte is kept: the metadata of the file and of the
DataArray, the other attributes and the layout of the XML. The script stops on any file that
does not hold exactly those values in that form.

Usage: python mask_to_label.py IN_FILE OUT_FILE
"""

import base64
import re
import sys
import zlib

import numpy as np

OLD_TABLE = re.compile(
    r'<LabelTable>\s*<Label Key="0" Red="1" Green="1" Blue="1" Alpha="0">'
    r'<!\[CDATA\[\?\?\?\]\]></Label>\s*</LabelTable>'
)
NEW_TABLE = (
    '<LabelTable>\n'
    '{0}   <Label Key="0" Red="1" Green="1" Blue="1" Alpha="0"><![CDATA[medial wall]]></Label>\n'
    '{0}   <Label Key="1" Red="1" Green="1" Blue="1" Alpha="1"><![CDATA[cortex]]></Label>\n'
    '{0}</LabelTable>'
)


def attr(tag, name):
    found = re.findall(rf'\b{name}="([^"]*)"', tag)
    if len(found) != 1:
        raise SystemExit(f'{src}: DataArray has {len(found)} {name} attributes')
    return found[0]


src, out = sys.argv[1:3]
with open(src, 'rb') as f:
    text = f.read().decode('utf-8')

arrays = re.findall(r'<DataArray\b[^>]*>', text)
data = re.findall(r'<Data>(.*?)</Data>', text, re.S)
tables = OLD_TABLE.findall(text)
if len(arrays) != 1 or len(data) != 1 or len(tables) != 1:
    raise SystemExit(f'{src}: {len(arrays)} DataArrays, {len(data)} Data, {len(tables)} tables')
tag = arrays[0]
intent = attr(tag, 'Intent')
if intent not in ('NIFTI_INTENT_NONE', 'NIFTI_INTENT_NORMAL'):
    raise SystemExit(f'{src}: Intent {intent}')
if (attr(tag, 'DataType'), attr(tag, 'Encoding'), attr(tag, 'Dimensionality')) != (
    'NIFTI_TYPE_FLOAT32', 'GZipBase64Binary', '1'
) or attr(tag, 'ExternalFileName'):
    raise SystemExit(f'{src}: not a one-dimensional float32 GZipBase64Binary array')
order = {'LittleEndian': '<', 'BigEndian': '>'}[attr(tag, 'Endian')]

values = np.frombuffer(zlib.decompress(base64.b64decode(data[0])), dtype=order + 'f4')
if values.size != int(attr(tag, 'Dim0')) or not np.isin(values, (0.0, 1.0)).all():
    raise SystemExit(f'{src}: values other than 0 and 1, or a wrong count')
payload = base64.b64encode(zlib.compress((values == 1).astype(order + 'i4').tobytes()))

new_tag = re.sub(r'\bIntent="[^"]*"', 'Intent="NIFTI_INTENT_LABEL"', tag)
new_tag = re.sub(r'\bDataType="[^"]*"', 'DataType="NIFTI_TYPE_INT32"', new_tag)
indent = re.search(r'([ \t]*)<LabelTable>', text).group(1)
text = OLD_TABLE.sub(lambda m: NEW_TABLE.format(indent), text)
text = text.replace(tag, new_tag, 1)
text = re.sub(r'<Data>.*?</Data>', lambda m: f'<Data>{payload.decode("ascii")}</Data>', text,
              count=1, flags=re.S)
with open(out, 'wb') as f:
    f.write(text.encode('utf-8'))
