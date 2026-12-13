CXX ?= g++
CXXFLAGS ?= -std=c++17 -Wall -Wextra -Wpedantic
TARGET := uji_layanan
SOURCE := uji_layanan.cpp

.PHONY: all test clean

all: $(TARGET)

$(TARGET): $(SOURCE) layanan_laundry.hpp
	$(CXX) $(CXXFLAGS) $(SOURCE) -o $(TARGET)

test: $(TARGET)
	./$(TARGET)

clean:
	rm -f $(TARGET)
