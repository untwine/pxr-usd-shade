import os
import sys

from conan import ConanFile
from conan.errors import ConanInvalidConfiguration
from conan.tools.cmake import CMake, CMakeDeps, CMakeToolchain, cmake_layout
from conan.tools.files import copy


class PxrUsdShadeConan(ConanFile):
    name = "pxr-usd-shade"
    version = "26.11"
    package_type = "library"
    license = "LicenseRef-TOST-1.0"
    homepage = "https://github.com/untwine/pxr-usd-shade"
    url = "https://github.com/untwine/pxr-usd-shade"
    description = "Shading schemas used in OpenUSD"
    topics = ("pixar", "open-usd")

    settings = "os", "compiler", "build_type", "arch"
    options = {
        "shared": [True, False],
        "fPIC": [True, False],
        "build_tests": [True, False],
        "precompiled_headers": [True, False],
        "python_version": ["ANY", None],
    }
    default_options = {
        "shared": True,
        "fPIC": True,
        "build_tests": False,
        "precompiled_headers": False,
        "python_version": None,
    }

    exports_sources = "CMakeLists.txt", "cmake/*", "src/*", "LICENSE.txt", "NOTICE.txt"

    def config_options(self):
        if self.settings.os == "Windows":
            del self.options.fPIC

    def configure(self):
        if self.options.shared:
            self.options.rm_safe("fPIC")
        if self.options.python_version:
            self.options["pxr-tf"].python_version = self.options.python_version
            self.options["pxr-vt"].python_version = self.options.python_version
            self.options["pxr-sdf"].python_version = self.options.python_version
            self.options["pxr-sdr"].python_version = self.options.python_version
            self.options["pxr-usd"].python_version = self.options.python_version
            self.options["pxr-usd-geom"].python_version = self.options.python_version
            self.options["pxr-boost"].python_version = self.options.python_version

    def requirements(self):
        self.requires("pxr-tf/26.11", transitive_headers=True)
        self.requires("pxr-vt/26.11", transitive_headers=True)
        self.requires("pxr-js/26.11", transitive_headers=True)
        self.requires("pxr-sdf/26.11", transitive_headers=True)
        self.requires("pxr-sdr/26.11", transitive_headers=True)
        self.requires("pxr-usd/26.11", transitive_headers=True)
        self.requires("pxr-usd-geom/26.11", transitive_headers=True)
        self.requires("onetbb/2023.1.0", transitive_headers=True, transitive_libs=True)
        if self.options.python_version:
            self.requires("pxr-boost/26.11")

    def validate(self):
        if self.options.python_version:
            actual = f"{sys.version_info.major}.{sys.version_info.minor}"
            if str(self.options.python_version) != actual:
                raise ConanInvalidConfiguration(
                    f"python_version={self.options.python_version} requested, "
                    f"but Conan is running under Python {actual}."
                )

    def layout(self):
        cmake_layout(self)

    def generate(self):
        tc = CMakeToolchain(self)
        tc.variables["BUILD_TESTS"] = bool(self.options.build_tests)
        tc.variables["BUILD_PYTHON_BINDINGS"] = bool(self.options.python_version)
        tc.variables["ENABLE_PRECOMPILED_HEADERS"] = bool(self.options.precompiled_headers)
        if self.options.python_version:
            tc.variables["Python_EXECUTABLE"] = sys.executable.replace("\\", "/")
        tc.generate()
        deps = CMakeDeps(self)
        deps.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        copy(self, "LICENSE.txt", self.source_folder,
             os.path.join(self.package_folder, "licenses"))
        copy(self, "NOTICE.txt", self.source_folder,
             os.path.join(self.package_folder, "licenses"))
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.set_property("cmake_find_mode", "none")
        self.cpp_info.set_property("system_package_version", "0.26.11")
        self.cpp_info.builddirs = ["share/cmake/pxr-usd-shade"]
        self.cpp_info.libs = ["PxrUsdShade"]
        self.runenv_info.append_path(
            "PXR_PLUGINPATH_NAME", os.path.join(self.package_folder, "lib", "usd", "usdShade", "resources")
        )
