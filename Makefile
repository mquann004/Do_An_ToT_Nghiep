.PHONY: run1 run2 clean

run1: main.c 
	gcc -o Outrun1 main.c

run2: main1.c 
	gcc -o Outrun2 main1.c

clean:
	rm -f Outrun1 Outrun2