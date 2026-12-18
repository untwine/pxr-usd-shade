if (WIN32)
    # Patch CMake's 'add_test' to extend the DLL search path on Windows. Use the
    # target name associated with the test, if it is also a CMake target.

    macro(add_test)
        _add_test(${ARGV})

        cmake_parse_arguments("" "" "NAME" "" ${ARGV})
        if (TARGET ${_NAME})
            set(DLL_DIRS $<TARGET_RUNTIME_DLL_DIRS:${_NAME}>)
        else()
            set(DLL_DIRS $<TARGET_RUNTIME_DLL_DIRS:pyUsdShade>)
        endif()
        set(DLL_DIRS
            ${DLL_DIRS}
            "${onetbb_LIB_DIRS_RELEASE}"
            "${onetbb_BIN_DIRS_RELEASE}"
        )
        set_tests_properties(${_NAME}
            PROPERTIES ENVIRONMENT
            "PATH=$<JOIN:$<SHELL_PATH:${DLL_DIRS}>,\;>")
    endmacro()
endif()

# Test scripts are laid out per configuration, mirroring upstream's installed
# 'tests' directory.
set(_testDir "${CMAKE_CURRENT_BINARY_DIR}/$<CONFIG>")

set(PATH_SEP $<IF:$<BOOL:${WIN32}>,$<SEMICOLON>,:>)

set(_plugins
    "$<TARGET_FILE_DIR:usdShade>/usd/usdShade/resources/plugInfo_$<CONFIG>.json"
    "$<TARGET_FILE_DIR:pxr::sdf>/usd/sdf/resources/plugInfo.json"
    "$<TARGET_FILE_DIR:pxr::sdr>/usd/sdr/resources/plugInfo.json"
    "$<TARGET_FILE_DIR:pxr::usd>/usd/usd/resources/plugInfo.json"
    "$<TARGET_FILE_DIR:pxr::usdGeom>/usd/usdGeom/resources/plugInfo.json"
    "$<TARGET_FILE_DIR:pxr::ar>/usd/ar/resources/plugInfo.json"
)

set(_pythonPath
    "$<TARGET_FILE_DIR:pxr::pyTf>/../.."
    "$<TARGET_FILE_DIR:pxr::pyGf>/../.."
    "$<TARGET_FILE_DIR:pxr::pyTrace>/../.."
    "$<TARGET_FILE_DIR:pxr::pyTs>/../.."
    "$<TARGET_FILE_DIR:pxr::pyVt>/../.."
    "$<TARGET_FILE_DIR:pxr::pyWork>/../.."
    "$<TARGET_FILE_DIR:pxr::pyPlug>/../.."
    "$<TARGET_FILE_DIR:pxr::pyAr>/../.."
    "$<TARGET_FILE_DIR:pxr::pyKind>/../.."
    "$<TARGET_FILE_DIR:pxr::pySdf>/../.."
    "$<TARGET_FILE_DIR:pxr::pyPcp>/../.."
    "$<TARGET_FILE_DIR:pxr::pySdr>/../.."
    "$<TARGET_FILE_DIR:pxr::pyUsd>/../.."
    "$<TARGET_FILE_DIR:pxr::pyUsdGeom>/../.."
    "$<TARGET_FILE_DIR:pyUsdShade>/../.."
)

list(JOIN _plugins "${PATH_SEP}" _plugins)
list(JOIN _pythonPath "${PATH_SEP}" _pythonPath)

set(testWrapper
    "${Python_EXECUTABLE}"
    "${CMAKE_CURRENT_SOURCE_DIR}/testWrapper.py"
    "--env-var=PXR_PLUGINPATH_NAME=${_plugins}"
)

add_executable(testUsdShadeHasConnectableAPI testUsdShadeHasConnectableAPI.cpp)
target_link_libraries(testUsdShadeHasConnectableAPI PUBLIC pxr::tf usdShade pxr::usdGeom)
add_test(NAME testUsdShadeHasConnectableAPI
    COMMAND ${testWrapper}
        "$<TARGET_FILE:testUsdShadeHasConnectableAPI>"
)

if(BUILD_PYTHON_BINDINGS)
    set(_scripts
        testUsdShadeBinding.py
        testUsdShadeConnectability.py
        testUsdShadeConnectableAPIBehavior.py
        testUsdShadeCoordSysAPI.py
        testUsdShadeCoordSysAPIDeprecated.py
        testUsdShadeGetValueProducingAttribute.py
        testUsdShadeInterfaceInputConsumers.py
        testUsdShadeMaterialAuthoring.py
        testUsdShadeMaterialBaseMaterial.py
        testUsdShadeMaterialBindFaceSubset.py
        testUsdShadeMaterialBinding.py
        testUsdShadeMaterialOutputs.py
        testUsdShadeMaterialSpecializesBaseComposition.py
        testUsdShadeNodeGraphs.py
        testUsdShadeShaderDef.py
        testUsdShadeShaders.py
        testUsdShadeUdimUtils.py
    )
    foreach(_script ${_scripts})
        file(GENERATE OUTPUT "${_testDir}/${_script}" INPUT "${_script}")
    endforeach()

    list(APPEND testWrapper
        "--env-var=PYTHONPATH=${_pythonPath}"
    )

    add_test(NAME testUsdShadeBinding
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeBinding.py"
    )

    add_test(NAME testUsdShadeConnectableAPIBehavior
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeConnectableAPIBehavior.py"
            --testenv-dir=testUsdShadeConnectableAPIBehavior
    )

    add_test(NAME testUsdShadeCoordSysAPI
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeCoordSysAPI.py"
            --testenv-dir=testUsdShadeCoordSysAPI
    )

    # Upstream lost this registration when it dropped pxr_install_test_dir.
    add_test(NAME testUsdShadeCoordSysAPIDeprecated
        COMMAND ${testWrapper}
            "--env-var=USD_SHADE_COORD_SYS_IS_MULTI_APPLY=False"
            "${_testDir}/testUsdShadeCoordSysAPIDeprecated.py"
            --testenv-dir=testUsdShadeCoordSysAPIDeprecated
    )

    add_test(NAME testUsdShadeGetValueProducingAttribute
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeGetValueProducingAttribute.py"
            --testenv-dir=testUsdShadeGetValueProducingAttribute
    )

    add_test(NAME testUsdShadeMaterialAuthoring
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialAuthoring.py"
            --testenv-dir=testUsdShadeMaterialAuthoring
            --diff-compare=char_shading.usda
            --diff-compare=char_shading_compact.usda
    )

    add_test(NAME testUsdShadeMaterialBinding
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialBinding.py"
            --testenv-dir=testUsdShadeMaterialBinding
    )

    add_test(NAME testUsdShadeMaterialOutputs
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialOutputs.py"
    )

    add_test(NAME testUsdShadeMaterialBindFaceSubset
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialBindFaceSubset.py"
            --testenv-dir=testUsdShadeMaterialBindFaceSubset
            --diff-compare=SphereWithMaterialBind.usda
    )

    add_test(NAME testUsdShadeShaders
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeShaders.py"
    )

    add_test(NAME testUsdShadeShaderDef
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeShaderDef.py"
            --testenv-dir=testUsdShadeShaderDef
    )

    add_test(NAME testUsdShadeNodeGraphs
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeNodeGraphs.py"
    )

    add_test(NAME testUsdShadeMaterialBaseMaterial
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialBaseMaterial.py"
            --testenv-dir=testUsdShadeMaterialBaseMaterial
            --diff-compare=test_base_material_specializes.usda
    )

    add_test(NAME testUsdShadeMaterialSpecializesBaseComposition
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeMaterialSpecializesBaseComposition.py"
            --testenv-dir=testUsdShadeMaterialSpecializesBaseComposition
    )

    add_test(NAME testUsdShadeInterfaceInputConsumers
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeInterfaceInputConsumers.py"
    )

    add_test(NAME testUsdShadeConnectability
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeConnectability.py"
    )

    add_test(NAME testUsdShadeConnectability_OldEncoding
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeConnectability.py"
    )

    add_test(NAME testUsdShadeUdimUtils
        COMMAND ${testWrapper}
            "${_testDir}/testUsdShadeUdimUtils.py"
            --testenv-dir=testUsdShadeUdimUtils
    )
endif()
