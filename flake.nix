{
  description = "Proxigap CAS / empirics shell (Sage, PARI/GP, Python)";

  inputs = {
    # Prefer nixos-unstable: sage is large but usually available as a binary cache hit.
    # Pin via flake.lock after `nix flake lock`.
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = import nixpkgs {
            inherit system;
            config.allowUnfree = false;
          };
          # pkgs.sage is the sage-tests wrapper; its installCheck runs the full
          # doctest suite (--long --all), which can take many hours on cache miss.
          # For a CAS shell we only need the sage binary (sage-with-env).
          sageNoTests = pkgs.sage.overrideAttrs (_: {
            doInstallCheck = false;
          });
        in
        {
          default = pkgs.mkShell {
            packages = [
              sageNoTests
              pkgs.pari
              pkgs.python3
            ];
          };
        }
      );
    };
}
