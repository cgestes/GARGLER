# ChordSeq hardware references

- Front build photo: https://user-images.githubusercontent.com/97026614/150731201-aff2b512-5bf7-41cf-ba18-e26e32674c4d.JPG
- Layout drawing: https://user-images.githubusercontent.com/97026614/178217350-445b252a-9e8b-4062-8974-dd1c8840f9fd.jpg
- Dailywell 8M manufacturer drawing, mirrored by distributor: https://www.mantech.co.za/Datasheets/Products/8M-DAILYWELL-180601A.pdf
- BOM part: 8MS8P1B05VS2QES. The B05 drawing shows a 10-48 UNS threaded bushing; its larger 6.10 mm base flange stays behind the panel. The supplied 5.101 mm clearance-hole size is retained for the three pushbuttons. Verify actual shaft height, caps and panel standoff during physical fitting.
- Original sequencer and firmware credit: https://github.com/TimMJN/Arduino-Sequencer

The Thonk PCB rear view is mapped into panel front coordinates using X = 73.211 - pcb_X; Y from the lower edge = pcb_Y + 12.463 mm. Pot and switch slot centres, paired jack/LED pins and button pin groups independently identify all 65 components.
