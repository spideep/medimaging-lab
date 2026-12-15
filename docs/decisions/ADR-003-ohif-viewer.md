# ADR-003: OHIF Viewer Integration

**Status:** Accepted for MVP\
**Date:** 2026-12-15\
**Project:** MedImaging Lab

## 1. Context

MedImaging Lab requires a web-based medical imaging viewer capable of retrieving and displaying DICOM studies stored in Orthanc.

The viewer must support DICOMweb interoperability while keeping medical imaging infrastructure separate from application-specific business logic.

Developing a custom DICOM viewer would introduce significant complexity involving image decoding, rendering, navigation, and medical imaging visualization tools.

## 2. Decision

Adopt **OHIF Viewer** as an independent web application, connected to Orthanc through DICOMweb.

Use **Nginx as a reverse proxy** to route browser requests to OHIF and Orthanc.

The architecture will consist of:

- **OHIF:** DICOM image visualization.
- **Nginx:** HTTP reverse proxy and unified browser origin.
- **Orthanc:** DICOM storage and DICOMweb services.
- **Node.js:** Application-specific business logic and future access control.

OHIF will initially run independently from the Angular application.

## 3. Architecture

```text
Browser
   |
   | HTTP
   v
Nginx Reverse Proxy
   |
   +---- / ----------> OHIF Viewer
   |
   +---- /dicom-web/ -> Orthanc
                             |
                             v
                       DICOM Storage
```

Nginx provides a single browser origin for OHIF and DICOMweb requests.

OHIF communicates with Orthanc using:

- **QIDO-RS:** Discover studies and series.
- **WADO-RS:** Retrieve images and metadata.

STOW-RS remains available through Orthanc but is not required for the viewer's primary workflow.

## 4. Alternatives Considered

### Alternative A: Develop a custom Angular DICOM viewer

Rejected for the MVP due to the complexity of implementing and maintaining medical image rendering and visualization capabilities.

### Alternative B: Embed OHIF directly into Angular

Deferred because embedding introduces additional integration and lifecycle concerns without providing immediate value to the MVP.

### Alternative C: Deploy OHIF independently behind Nginx

**Selected.**

This approach provides clear separation of responsibilities and allows OHIF to evolve independently from the application frontend.

## 5. Rationale

- **Interoperability:** OHIF supports DICOMweb.
- **Separation of concerns:** Visualization remains independent of application orchestration.
- **Reduced complexity:** Reuses established medical imaging visualization functionality.
- **Maintainability:** OHIF can be configured and updated independently.
- **Reproducibility:** Docker Compose provides a consistent development environment.
- **Extensibility:** Supports future integration with Angular and application-specific workflows.

## 6. Security Considerations

The current MVP uses Orthanc HTTP Basic authentication.

Nginx forwards requests to Orthanc but does not independently implement authentication or study-level authorization.

The reverse proxy avoids direct browser access to Orthanc's internal network address, but it does not automatically provide access control.

Future security improvements may include:

- Authentication managed by the application backend.
- Authorization based on user and study permissions.
- HTTPS for external communications.
- Controlled access to DICOMweb resources.
- Audit logging without exposing sensitive patient information.

The current configuration is intended exclusively for local development.

## 7. Consequences

### Positive

- Functional DICOM visualization without implementing a custom viewer.
- Standardized communication using DICOMweb.
- Independent deployment of visualization components.
- Clear separation between imaging infrastructure and application logic.

### Trade-offs and Limitations

- Additional infrastructure component: Nginx.
- Dependency on OHIF and its configuration.
- Authentication and authorization require further development.
- Browser-based visualization introduces network and performance considerations.
- The current implementation has not been validated for clinical use.

## 8. Validation

The local integration has been successfully verified.

The following capabilities were demonstrated:

- OHIF starts using its configured Docker deployment.
- OHIF retrieves the study list from the local Orthanc instance.
- A synthetic DICOM study is successfully discovered.
- OHIF retrieves image data through WADO-RS.
- HTTP 200 responses are observed for image retrieval.
- Cornerstone3D renders the synthetic image in the browser.

The validated study contains a single synthetic DICOM instance with a 16 × 16 pixel image.

These results demonstrate functional integration but do not establish production readiness, clinical suitability, or study-level authorization.

## 9. Future Considerations

Potential future improvements include:

- Integration with the Angular frontend.
- Study-level authorization through an application-controlled proxy.
- Performance testing for large medical imaging studies.
- Streaming and controlled concurrency where appropriate.
- Improved observability and monitoring.

These improvements are outside the current module scope.

## 10. Related Decisions

- **ADR-001:** Orthanc as DICOM Server.
- **ADR-002:** DICOMweb as the Primary Interoperability Interface.

## 11. References

- [OHIF Documentation](https://docs.ohif.org/)
- [OHIF DICOMweb Data Source](https://docs.ohif.org/configuration/datasources/dicom-web/)
- [Orthanc DICOMweb Plugin](https://orthanc.uclouvain.be/book/plugins/dicomweb.html)
- [DICOM PS3.18: Web Services](https://dicom.nema.org/medical/dicom/current/output/html/part18.html)