// Copyright 2016 Pixar
//
// Licensed under the terms set forth in the LICENSE.txt file available at
// https://openusd.org/license.
//
////////////////////////////////////////////////////////////////////////

#include <pxr/usdShade/pxr.h>
#include <pxr/tf/registryManager.h>
#include <pxr/tf/scriptModuleLoader.h>
#include <pxr/tf/token.h>

#include <vector>

USDSHADE_NAMESPACE_OPEN_SCOPE

TF_REGISTRY_FUNCTION(TfScriptModuleLoader) {
    // List of direct dependencies for this library.
    const std::vector<TfToken> reqs = {
        TfToken("tf"),
        TfToken("vt"),
        TfToken("js"),
        TfToken("sdf"),
        TfToken("sdr"),
        TfToken("usd"),
        TfToken("usdGeom"),
        TfToken("boost-python")
    };
    TfScriptModuleLoader::GetInstance().
        RegisterLibrary(TfToken("usdShade"), TfToken("pxr.UsdShade"), reqs);
}

USDSHADE_NAMESPACE_CLOSE_SCOPE
