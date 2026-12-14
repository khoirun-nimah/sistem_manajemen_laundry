CXX ?= g++
CXXFLAGS ?= -std=c++17 -Wall -Wextra -Wpedantic

.PHONY: all app run test test-class test-manager test-app clean

all: laundry_app

laundry_app: laundry_app.cpp Modul-Khoirun-Nimah/laundry_manager.hpp Modul-Nur-Adyatma/layanan_laundry.hpp
	$(CXX) $(CXXFLAGS) laundry_app.cpp -o laundry_app

uji_layanan: Modul-Nur-Adyatma/uji_layanan.cpp Modul-Nur-Adyatma/layanan_laundry.hpp
	$(CXX) $(CXXFLAGS) Modul-Nur-Adyatma/uji_layanan.cpp -o uji_layanan

uji_manager: Modul-Khoirun-Nimah/uji_manager.cpp Modul-Khoirun-Nimah/laundry_manager.hpp Modul-Nur-Adyatma/layanan_laundry.hpp
	$(CXX) $(CXXFLAGS) Modul-Khoirun-Nimah/uji_manager.cpp -o uji_manager

run: laundry_app
	./laundry_app

test-class: uji_layanan
	./uji_layanan

test-manager: uji_manager
	./uji_manager

test-app: laundry_app
	python3 uji_aplikasi.py

test: test-class test-manager test-app

clean:
	rm -f laundry_app uji_layanan uji_manager laundry_app.exe uji_layanan.exe uji_manager.exe
