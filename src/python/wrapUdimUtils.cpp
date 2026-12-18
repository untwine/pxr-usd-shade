//
// Copyright 2023 Pixar
//
// Licensed under the terms set forth in the LICENSE.txt file available at
// https://openusd.org/license.
//
#include <pxr/usdShade/pxr.h>

#include <pxr/boost/python/class.hpp>
#include <pxr/boost/python/def.hpp>
#include <pxr/boost/python/object.hpp>
#include <pxr/boost/python/scope.hpp>
#include <pxr/boost/python/tuple.hpp>

#include <pxr/usdShade/udimUtils.h>


USDSHADE_NAMESPACE_USING_DIRECTIVE

using namespace pxr_boost::python;

void wrapUsdShadeUdimUtils()
{
    class_<UsdShadeUdimUtils>("UdimUtils", no_init)
        .def("IsUdimIdentifier", 
            UsdShadeUdimUtils::IsUdimIdentifier,
            (arg("identifier")))
        .staticmethod("IsUdimIdentifier")

        .def("ResolveUdimTilePaths", 
            UsdShadeUdimUtils::ResolveUdimTilePaths,
            (arg("udimPath"), arg("layer")))
        .staticmethod("ResolveUdimTilePaths")

        .def("ReplaceUdimPattern",
            UsdShadeUdimUtils::ReplaceUdimPattern,
            (arg("identifierWithPattern"), arg("replacement")))
        .staticmethod("ReplaceUdimPattern")

        .def("ResolveUdimPath",
            UsdShadeUdimUtils::ResolveUdimPath,
            (arg("udimPath"), arg("layer")))
        .staticmethod("ResolveUdimPath")
        ;

}
