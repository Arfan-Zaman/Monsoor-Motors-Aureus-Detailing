// Free subject cut-out with Apple Vision (macOS 14+). Made 24 Dec 2026.
// Usage: swift Tools/cutout_vision.swift IN.jpg OUT.png
import Foundation
import Vision
import CoreImage
import AppKit

let a = CommandLine.arguments
guard a.count == 3 else { print("usage: cutout_vision.swift IN OUT.png"); exit(1) }
let src = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: src)
try h.perform([req])
guard let r = req.results?.first else { print("no subject found"); exit(2) }
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: out, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print("ok")
