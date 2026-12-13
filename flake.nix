{
  description = "Deterministic schema image generator";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.11";
  inputs.flake-utils.url = "github:numtide/flake-utils";
  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        py = pkgs.python311.withPackages (p: with p; [ matplotlib pillow pytest ]);
      in {
        devShells.default = pkgs.mkShell {
          packages = [ py pkgs.just pkgs.git pkgs.jq pkgs.nodejs_22 ];
          shellHook = ''export PYTHONPATH=$PWD/src'';
        };
      });
}
