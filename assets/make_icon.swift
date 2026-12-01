// Icône de MiCONE (1024 px) : le motif motif.png posé sur un carré à coins arrondis en aplat, sans effet ni contour (règle Socle).
// swift make_icon.swift icon.png
import AppKit

let out = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "icon.png"
let motif = NSImage(contentsOfFile: "motif.png")!.cgImage(forProposedRect: nil, context: nil, hints: nil)!
// Boîte des pixels visibles du motif, pour le centrer.
let w = motif.width, h = motif.height
let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: CGColorSpace(name: CGColorSpace.sRGB)!,
                  bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
c.draw(motif, in: CGRect(x: 0, y: 0, width: w, height: h))
let px = c.data!.assumingMemoryBound(to: UInt8.self)
var x0 = w, x1 = 0, y0 = h, y1 = 0
for y in 0..<h { for x in 0..<w where px[(y * w + x) * 4 + 3] > 8 { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y) } }
let net = motif.cropping(to: CGRect(x: x0, y: y0, width: x1 - x0 + 1, height: y1 - y0 + 1))!

let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 1024, pixelsHigh: 1024, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
                           colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
let ctx = NSGraphicsContext.current!.cgContext
NSColor(srgbRed: 0x23 / 255, green: 0x23 / 255, blue: 0x27 / 255, alpha: 1).setFill()
NSBezierPath(roundedRect: NSRect(x: 100, y: 100, width: 824, height: 824), xRadius: 185, yRadius: 185).fill()
let k = 576 / CGFloat(max(net.width, net.height))
let t = CGSize(width: CGFloat(net.width) * k, height: CGFloat(net.height) * k)
ctx.interpolationQuality = .high
ctx.draw(net, in: CGRect(x: 512 - t.width / 2, y: 512 - t.height / 2, width: t.width, height: t.height))
NSGraphicsContext.restoreGraphicsState()
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: out))
