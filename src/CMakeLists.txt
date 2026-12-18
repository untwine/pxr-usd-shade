configure_file(
    pxr/usdShade/pxr.h.in
    ${CMAKE_CURRENT_BINARY_DIR}/pxr/usdShade/pxr.h
    @ONLY
)

add_library(usdShade
    pxr/usdShade/connectableAPI.cpp
    pxr/usdShade/connectableAPIBehavior.cpp
    pxr/usdShade/coordSysAPI.cpp
    pxr/usdShade/input.cpp
    pxr/usdShade/material.cpp
    pxr/usdShade/materialBindingAPI.cpp
    pxr/usdShade/nodeDefAPI.cpp
    pxr/usdShade/nodeGraph.cpp
    pxr/usdShade/output.cpp
    pxr/usdShade/shader.cpp
    pxr/usdShade/shaderDefParser.cpp
    pxr/usdShade/shaderDefUtils.cpp
    pxr/usdShade/tokens.cpp
    pxr/usdShade/udimUtils.cpp
    pxr/usdShade/utils.cpp
)

target_include_directories(usdShade
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>
        $<BUILD_INTERFACE:${CMAKE_CURRENT_BINARY_DIR}>
        $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>
)

# Compile features can only raise the effective standard, so this can't be
# undercut by a toolchain file that pre-sets CMAKE_CXX_STANDARD lower.
target_compile_features(usdShade PUBLIC cxx_std_17)

target_link_libraries(usdShade
    PUBLIC
        pxr::tf
        pxr::vt
        pxr::js
        pxr::sdf
        pxr::sdr
        pxr::usd
        pxr::usdGeom
        TBB::tbb
)

if(SKBUILD AND APPLE)
    set_target_properties(usdShade PROPERTIES INSTALL_RPATH "@loader_path")
elseif(SKBUILD AND NOT WIN32)
    set_target_properties(usdShade PROPERTIES INSTALL_RPATH "$ORIGIN")
elseif(NOT WIN32)
    set_target_properties(usdShade PROPERTIES INSTALL_RPATH_USE_LINK_PATH TRUE)
endif()

if(BUILD_PYTHON_BINDINGS)
    target_sources(usdShade
        PRIVATE
            pxr/usdShade/moduleDeps.cpp
    )

    target_link_libraries(usdShade
        PUBLIC
            pxr::boost-python
    )

    add_subdirectory(python)
endif()

if (ENABLE_PRECOMPILED_HEADERS)
    target_precompile_headers(usdShade
        PRIVATE
            pxr/usdShade/pch.h
    )
endif()

if(MSVC)
    target_compile_options(usdShade PRIVATE /bigobj)
endif()

set_target_properties(usdShade
    PROPERTIES
        POSITION_INDEPENDENT_CODE ON
        OUTPUT_NAME "PxrUsdShade"
)

target_compile_definitions(usdShade
    PRIVATE
        USDSHADE_EXPORTS=1
        MFB_PACKAGE_MODULE=UsdShade
        MFB_PACKAGE_NAME=usdShade
        MFB_ALT_PACKAGE_NAME=usdShade
)

if(SKBUILD)
    set(_lib_prefix "../../.libs/")
    set(_build_dir "../pluginfo/usdShade/resources")
else()
    set(_lib_prefix "../../")
    set(_build_dir "usd/usdShade/resources")
endif()

set(PLUG_INFO_LIBRARY_PATH "${_lib_prefix}$<TARGET_FILE_NAME:usdShade>")
configure_file(pxr/usdShade/plugInfo.json plugInfo.json @ONLY)

file(
    GENERATE
    OUTPUT "$<TARGET_FILE_DIR:usdShade>/usd/usdShade/resources/plugInfo_$<CONFIG>.json"
    INPUT "${CMAKE_CURRENT_BINARY_DIR}/plugInfo.json"
)

# The schema registry reads generatedSchema.usda next to plugInfo.json.
add_custom_command(TARGET usdShade POST_BUILD
    COMMAND "${CMAKE_COMMAND}" -E copy_if_different
        "${CMAKE_CURRENT_SOURCE_DIR}/pxr/usdShade/generatedSchema.usda"
        "$<TARGET_FILE_DIR:usdShade>/usd/usdShade/resources/generatedSchema.usda"
)

install(
    FILES "$<TARGET_FILE_DIR:usdShade>/usd/usdShade/resources/plugInfo_$<CONFIG>.json"
    DESTINATION "${CMAKE_INSTALL_LIBDIR}/${_build_dir}"
    RENAME plugInfo.json
)

install(
    FILES pxr/usdShade/generatedSchema.usda
    DESTINATION "${CMAKE_INSTALL_LIBDIR}/${_build_dir}"
)

install(
    FILES pxr/usdShade/schema.usda
    DESTINATION "${CMAKE_INSTALL_LIBDIR}/${_build_dir}/usdShade"
)

target_sources(usdShade
    PUBLIC
        FILE_SET public_headers
        TYPE HEADERS
        BASE_DIRS
            ${CMAKE_CURRENT_SOURCE_DIR}
            ${CMAKE_CURRENT_BINARY_DIR}
        FILES
            ${CMAKE_CURRENT_BINARY_DIR}/pxr/usdShade/pxr.h
            pxr/usdShade/api.h
            pxr/usdShade/connectableAPI.h
            pxr/usdShade/connectableAPIBehavior.h
            pxr/usdShade/coordSysAPI.h
            pxr/usdShade/input.h
            pxr/usdShade/material.h
            pxr/usdShade/materialBindingAPI.h
            pxr/usdShade/nodeDefAPI.h
            pxr/usdShade/nodeGraph.h
            pxr/usdShade/output.h
            pxr/usdShade/shader.h
            pxr/usdShade/shaderDefParser.h
            pxr/usdShade/shaderDefUtils.h
            pxr/usdShade/tokens.h
            pxr/usdShade/types.h
            pxr/usdShade/udimUtils.h
            pxr/usdShade/utils.h
)

install(
    TARGETS usdShade EXPORT ${PROJECT_NAME}
    FILE_SET public_headers
    RUNTIME DESTINATION ${CMAKE_INSTALL_LIBDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
)

install(EXPORT ${PROJECT_NAME}
    FILE pxr-usd-shade-targets.cmake
    NAMESPACE pxr::
    DESTINATION ${CMAKE_INSTALL_DATAROOTDIR}/cmake/pxr-usd-shade
)
