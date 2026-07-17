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
          # Default pkgs.sage sets requireSageTests=true, which builds sage-tests
          # (full doctest suite, often ~1h) as a buildInput. Skip for the CAS shell.
          sage = pkgs.sage.override { requireSageTests = false; };
        in
        {
          default = pkgs.mkShell {
            packages = [
              sage
              pkgs.pari
              pkgs.python3
            ];
          };
        }
      );
    };
}
