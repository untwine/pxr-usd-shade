add_library(pyUsdShade SHARED
    module.cpp
    wrapConnectableAPI.cpp
    wrapCoordSysAPI.cpp
    wrapInput.cpp
    wrapMaterial.cpp
    wrapMaterialBindingAPI.cpp
    wrapNodeDefAPI.cpp
    wrapNodeGraph.cpp
    wrapOutput.cpp
    wrapShader.cpp
    wrapShaderDefParser.cpp
    wrapShaderDefUtils.cpp
    wrapTokens.cpp
    wrapTypes.cpp
    wrapUdimUtils.cpp
    wrapUtils.cpp
)

set_target_properties(pyUsdShade
    PROPERTIES
        PREFIX ""
        OUTPUT_NAME _usdShade
        RUNTIME_OUTPUT_DIRECTORY "$<CONFIG>/pxr/UsdShade"
        LIBRARY_OUTPUT_DIRECTORY "$<CONFIG>/pxr/UsdShade"
        ARCHIVE_OUTPUT_DIRECTORY "$<CONFIG>/pxr/UsdShade"
        POSITION_INDEPENDENT_CODE ON
)

target_include_directories(pyUsdShade
    PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>
        $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>
)

target_link_libraries(pyUsdShade
    PUBLIC
        usdShade
        pxr::boost-python
)

if(NOT WIN32)
    set(_rpath_prefix "$ORIGIN")
    if(APPLE)
        set(_rpath_prefix "@loader_path")
    endif()

    if(SKBUILD)
        set(_pyUsdShade_rpath "${_rpath_prefix}/../.libs")
    else()
        file(RELATIVE_PATH _pyUsdShade_libdir_rel
            "${CMAKE_INSTALL_PREFIX}/${CMAKE_INSTALL_PYTHON_LIBDIR}/pxr/UsdShade"
            "${CMAKE_INSTALL_PREFIX}/${CMAKE_INSTALL_LIBDIR}"
        )
        set(_pyUsdShade_rpath "${_rpath_prefix}/${_pyUsdShade_libdir_rel}")
    endif()

    set_target_properties(pyUsdShade PROPERTIES INSTALL_RPATH "${_pyUsdShade_rpath}")
    if(NOT SKBUILD)
        set_target_properties(pyUsdShade PROPERTIES INSTALL_RPATH_USE_LINK_PATH TRUE)
    endif()
endif()

if(WIN32)
    set_target_properties(pyUsdShade PROPERTIES SUFFIX ".pyd")
elseif(APPLE)
    set_target_properties(pyUsdShade PROPERTIES SUFFIX ".so")
endif()

if(MSVC)
    target_compile_options(pyUsdShade PRIVATE /bigobj)
endif()

target_compile_definitions(
    pyUsdShade
    PRIVATE
        BOOST_BIND_GLOBAL_PLACEHOLDERS
        BOOST_PYTHON_NO_PY_SIGNATURES
        MFB_PACKAGE_MODULE=UsdShade
        MFB_PACKAGE_NAME=usdShade
        MFB_ALT_PACKAGE_NAME=usdShade
)

file(
    GENERATE
    OUTPUT "$<TARGET_FILE_DIR:pyUsdShade>/__init__.py"
    INPUT "__init__.py"
)

install(
    TARGETS pyUsdShade EXPORT ${PROJECT_NAME}
    LIBRARY DESTINATION ${CMAKE_INSTALL_PYTHON_LIBDIR}/pxr/UsdShade
    RUNTIME DESTINATION ${CMAKE_INSTALL_PYTHON_LIBDIR}/pxr/UsdShade
)
install(
    FILES __init__.py
    DESTINATION ${CMAKE_INSTALL_PYTHON_LIBDIR}/pxr/UsdShade
)
