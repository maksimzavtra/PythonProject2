@"
@echo off
python src\assembler.py tests\programs\task1.asm tests\programs\task1.bin
python src\interpreter.py tests\programs\task1.bin tests\dump_task1.json --start 100 --end 207
"@ | Out-File -Encoding ascii run.bat