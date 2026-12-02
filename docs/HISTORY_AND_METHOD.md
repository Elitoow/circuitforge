# History and method

Private recovery contains four PAVI ECU LAB DEMO revisions, A0.1–A0.4. Recorded preview errors were 64, 4, 1 and 1. A0.4 was selected by relative completeness; version number alone was not used.

C.06 added schX and schY values to 53 named components. Removing these 106 properties from C.06 produces a token stream identical to B.06 after whitespace removal. Strict byte equality is false due to formatting. The 113 trace declarations match in sequence. Existing baseline tests verify component identity, values, footprints and PCB coordinates. F.06 did not edit the circuit.

Historical A0.4 source, pin mapping and schematic/PCB renders are not distributed. Recorded source, netlist and shorts checks passed; placement retains the J2_SD orientation warning. Full routing did not complete; recorded output includes 113 disconnected ports, 49 missing traces and one autorouter error.

The new synthetic LED example recorded three generated PCB paths and zero route errors. These tool outputs are not electrical analysis, fabrication approval or a physical test. The public page is static, not a generator, editor, router or simulator.
