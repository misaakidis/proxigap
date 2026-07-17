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
        in
        {
          default = pkgs.mkShell {
            packages = with pkgs; [
              sage
              pari
              python3
            ];
          };
        }
      );
    };
}
