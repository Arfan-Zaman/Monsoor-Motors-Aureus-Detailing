import Foundation
import Vision
import AppKit
// prints normalized text boxes (x y w h, origin bottom-left) for each image path argument
for p in CommandLine.arguments.dropFirst() {
  guard let img = NSImage(contentsOfFile: p), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
  let req = VNRecognizeTextRequest(); req.recognitionLevel = .accurate; req.usesLanguageCorrection = false
  try? VNImageRequestHandler(cgImage: cg).perform([req])
  for o in req.results ?? [] { let b = o.boundingBox
    print("\(p)\t\(b.origin.x)\t\(b.origin.y)\t\(b.width)\t\(b.height)\t\(o.topCandidates(1).first?.string ?? "")") }
}
