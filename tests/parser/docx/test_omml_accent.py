"""Draw an OMML accent with the LaTeX command its m:chr names."""

from __future__ import annotations

from xml.etree import ElementTree as ET

import pytest

from lightrag.parser.docx.omml import convert_omml_to_latex

pytestmark = pytest.mark.offline

MATH_NS = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'


@pytest.mark.parametrize(
    ("acc_pr", "expected"),
    [
        # No m:chr: ECMA-376 defaults the accent to U+0302, a circumflex.
        ("", r"\hat{x}"),
        ('<m:accPr><m:chr m:val="\u0305"/></m:accPr>', r"\bar{x}"),
        # Other writers spell a bar differently: U+0304 is the combining macron
        # (LibreOffice), U+203E the overline Pandoc writes for \bar.
        ('<m:accPr><m:chr m:val="\u0304"/></m:accPr>', r"\bar{x}"),
        ('<m:accPr><m:chr m:val="\u203e"/></m:accPr>', r"\bar{x}"),
        # Pandoc writes \mathring as U+030A, the combining ring above.
        ('<m:accPr><m:chr m:val="\u030a"/></m:accPr>', r"\mathring{x}"),
    ],
    ids=["default-hat", "overline-0305", "macron-0304", "overline-203e", "ring-030a"],
)
def test_accent_character_selects_command(acc_pr, expected):
    xml = (
        f"<m:oMath {MATH_NS}><m:acc>{acc_pr}"
        "<m:e><m:r><m:t>x</m:t></m:r></m:e></m:acc></m:oMath>"
    )
    assert convert_omml_to_latex(ET.fromstring(xml)) == expected
