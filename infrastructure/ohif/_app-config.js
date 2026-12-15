window.config = {
  routerBasename: "/",

  extensions: [],
  modes: [],

  showStudyList: true,

  dataSources: [
    {
      namespace: "@ohif/extension-default.dataSourceModule.dicomweb",

      sourceName: "dicomweb",

      configuration: {
        friendlyName: "MedImaging Lab OrthanC",
        name: "orthanc",

        qidoRoot: "/dicom-web",
        wadoRoot: "/dicom-web",
        wadoUriRoot: "/dicom-web",

        qidoSupportsIncludeField: true,
        supportsReject: false,

        imageRendering: "wadors",
        thumbnailRendering: "wadors",

        enableStudyLazyLoad: true,
        supportsFuzzyMatching: false,
        supportsWildcard: false,
      },
    },
  ],

  defaultDataSourceName: "dicomweb",
};
