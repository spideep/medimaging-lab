from pydicom.dataset import FileDataset, FileMetaDataset
from pydicom.uid import (
    SecondaryCaptureImageStorage,
    ExplicitVRLittleEndian,
    generate_uid
)
from datetime import datetime

meta = FileMetaDataset()
meta.MediaStorageSOPClassUID = SecondaryCaptureImageStorage
meta.MediaStorageSOPInstanceUID = generate_uid()
meta.TransferSyntaxUID = ExplicitVRLittleEndian

ds = FileDataset("sample.dcm",{},file_meta=meta)

ds.SOPClassUID = meta.MediaStorageSOPClassUID
ds.SOPInstanceUID = meta.MediaStorageSOPInstanceUID
ds.StudyInstanceUID = generate_uid()
ds.SeriesInstanceUID = generate_uid()
ds.PatientName = "Synthetic^Patient"
ds.PatientID = "TEST001"
ds.Modality = "OT"
ds.StudyDate = datetime.now().strftime('%Y%m%d')
ds.SeriesNumber = 1
ds.InstanceNumber = 1

ds.Rows = 16
ds.Columns = 16
ds.SamplesPerPixel = 1
ds.PhotometricInterpretation = "MONOCHROME2"
ds.BitsAllocated = 8
ds.BitsStored = 8
ds.PixelRepresentation = 0
ds.PixelData = bytes(range(256))

ds.save_as("sample.dcm", write_like_original=True)

print("StudyInstanceUID", ds.StudyInstanceUID)