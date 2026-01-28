import os
import argparse
from PIL import Image
import pillow_heif

imgPath = os.getcwd()
if(imgPath != '/Users/nshlmd/Downloads'):
    imgPath = os.chdir('/Users/nshlmd/Downloads')

parser = argparse.ArgumentParser(description='Get the file details')
parser.add_argument('-imgName', type=str, help='Enter the image filename')
args = parser.parse_args()

imgName = args.imgName

if pillow_heif.is_supported(imgName):
    heif_file = pillow_heif.open_heif(imgName)
    print("image size:", heif_file.size)
    print("image mode:", heif_file.mode)
    print("image data length:", len(heif_file.data))
    print("image data stride:", heif_file.stride)
