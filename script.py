from pathlib import Path

# Create directory structure for SWIFT and FIX messages
swift_dir = Path("/mnt/data/swift_messages")
fix_dir = Path("/mnt/data/fix_messages")
swift_dir.mkdir(parents=True, exist_ok=True)
fix_dir.mkdir(parents=True, exist_ok=True)

# Example SWIFT MT103 message content
swift_content = """{1:F01YOURBANKXXXX0000000000}{2:I103TARGETBICXXXXN}{3:{108:ILOVEFLASK}}{4:
:20:TRX123456789
:23B:CRED
:32A:250729USD10000,
:33B:USD10000,
:50K:/12345678
RAJEE CUSTOMER
123 MAIN ST
NEW YORK US
:59:/87654321
RECIPIENT NAME
456 OTHER ST
LONDON GB
:71A:OUR
-}"""

# Example FIX message content (New Order - Single)
fix_content = """8=FIX.4.2|9=176|35=D|49=CLIENT12|56=BROKER1|34=7|52=20250729-17:45:00.000|
11=ORDER12345|21=1|55=AAPL|54=1|38=100|40=2|44=185.25|59=0|10=129|"""

# Write the files
swift_file = swift_dir / "mt103_TRX123456789.txt"
fix_file = fix_dir / "new_order_ORDER12345.txt"
swift_file.write_text(swift_content)
fix_file.write_text(fix_content)

swift_file.name, fix_file.name
