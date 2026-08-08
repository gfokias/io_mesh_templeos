CPPFLAGS=-std=c++98 -g -fPIC $(shell python3-config --cflags)
LDFLAGS=$(shell python3-config --ldflags)

decompress.so: decompress.o module.o
	gcc $(LDFLAGS) $^ -shared -o $@

%.o: %.cpp
	g++ -c $(CPPFLAGS) -c $^ -o $@
