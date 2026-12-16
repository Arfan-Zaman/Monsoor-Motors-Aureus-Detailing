// One-car mask with macOS Vision (free, local). Keeps only the subject instance that covers
// the most of a central window (so neighbouring cars on the lot are dropped).
// Usage: swift Tools/car_cutout.swift /abs/in.jpg /abs/mask.png [cx cy]   (cx, cy: 0..1, default 0.5 0.55)
import Vision
import CoreImage
import AppKit

let a = CommandLine.arguments
let ci = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let cx = a.count > 4 ? Double(a[3])! : 0.5
let cy = a.count > 4 ? Double(a[4])! : 0.55
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: ci)
try h.perform([req])
guard let r = req.results?.first else { print("no subject"); exit(1) }

// instance label map (low-res), count label hits in a central window
let lm = r.instanceMask
CVPixelBufferLockBaseAddress(lm, .readOnly)
let w = CVPixelBufferGetWidth(lm), hgt = CVPixelBufferGetHeight(lm), bpr = CVPixelBufferGetBytesPerRow(lm)
let base = CVPixelBufferGetBaseAddress(lm)!.assumingMemoryBound(to: UInt8.self)
var counts = [Int: Int]()
let x0 = Int(Double(w) * (cx - 0.25)), x1 = Int(Double(w) * (cx + 0.25))
let y0 = Int(Double(hgt) * (cy - 0.2)), y1 = Int(Double(hgt) * (cy + 0.2))
for y in max(0, y0)..<min(hgt, y1) { for x in max(0, x0)..<min(w, x1) {
    let v = Int(base[y * bpr + x]); if v > 0 { counts[v, default: 0] += 1 } } }
CVPixelBufferUnlockBaseAddress(lm, .readOnly)
guard let best = counts.max(by: { $0.value < $1.value })?.key else { print("no subject in centre"); exit(1) }
print("instances", r.allInstances.count, "picked", best)

let mask = try r.generateScaledMaskForImage(forInstances: IndexSet(integer: best), from: h)
let m = CIImage(cvPixelBuffer: mask)
let cg = CIContext().createCGImage(m, from: m.extent)!
try NSBitmapImageRep(cgImage: cg).representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
print("ok", cg.width, cg.height)
