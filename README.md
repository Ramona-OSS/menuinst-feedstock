About menuinst-feedstock
========================

Feedstock license: [BSD-3-Clause](https://github.com/ramona-oss/mifs-feedstock/blob/main/LICENSE.txt)

Home: https://github.com/conda/menuinst/

Package license: BSD-3-Clause AND MIT

Summary: cross platform install of menu items

Documentation: https://conda.github.io/menuinst/

Current build status
====================


<table><tr>
    <td>GitHub Actions</td>
    <td>
      <a href="https://github.com/ramona-oss/mifs-feedstock/actions/workflows/conda-build.yml">
        <img src="https://github.com/ramona-oss/mifs-feedstock/actions/workflows/conda-build.yml/badge.svg?event=push&branch=main">
      </a>
    </td>
  </tr>
</table>

Current release info
====================

| Name | Downloads | Version | Platforms |
| --- | --- | --- | --- |
| [![Conda Recipe](https://img.shields.io/badge/recipe-menuinst-green.svg)](https://anaconda.org/ramonaoptics/menuinst) | [![Conda Downloads](https://img.shields.io/conda/dn/ramonaoptics/menuinst.svg)](https://anaconda.org/ramonaoptics/menuinst) | [![Conda Version](https://img.shields.io/conda/vn/ramonaoptics/menuinst.svg)](https://anaconda.org/ramonaoptics/menuinst) | [![Conda Platforms](https://img.shields.io/conda/pn/ramonaoptics/menuinst.svg)](https://anaconda.org/ramonaoptics/menuinst) |

Installing menuinst
===================

Installing `menuinst` from the `ramonaoptics` channel can be achieved by adding `ramonaoptics` to your channels with:

```
conda config --add channels ramonaoptics
conda config --set channel_priority strict
```

How to use
----------

<details>
<summary>With conda</summary>

```
conda install menuinst
```

</details>

<details>
<summary>With mamba</summary>

```
mamba install menuinst
```

</details>

<details>
<summary>With pixi</summary>

```
# for adding to your local project
pixi add menuinst
# for installing globally
pixi global install menuinst
```

</details>

Search package versions
-----------------------

It is possible to list all of the versions of `menuinst` available on your platform:

<details>
<summary>With conda</summary>

```
conda search menuinst --channel ramonaoptics
```

</details>

<details>
<summary>With mamba</summary>

```
mamba search menuinst --channel ramonaoptics
```

</details>

<details>
<summary>With pixi</summary>

```
pixi search menuinst --channel ramonaoptics
```

</details>

<details>
<summary>With mamba repoquery, which may provide more information</summary>

```
# Search all versions available on your platform:
mamba repoquery search menuinst --channel ramonaoptics

# List packages depending on `menuinst`:
mamba repoquery whoneeds menuinst --channel ramonaoptics

# List dependencies of `menuinst`:
mamba repoquery depends menuinst --channel ramonaoptics
```

</details>




Updating menuinst-feedstock
===========================

If you would like to improve the menuinst recipe or build a new
package version, please fork this repository and submit a PR. Upon submission,
your changes will be run on the appropriate platforms to give the reviewer an
opportunity to confirm that the changes result in a successful build. Once
merged, the recipe will be re-built and uploaded automatically to the
`ramonaoptics` channel, whereupon the built conda packages will be available for
everybody to install and use from the `ramonaoptics` channel.
Note that all branches in the ramona-oss/menuinst-feedstock are
immediately built and any created packages are uploaded, so PRs should be based
on branches in forks, and branches in the main repository should only be used to
build distinct package versions.

In order to produce a uniquely identifiable distribution:
 * If the version of a package **is not** being increased, please add or increase
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string).
 * If the version of a package **is** being increased, please remember to return
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string)
   back to 0.

Feedstock Maintainers
=====================

* [@carlodri](https://github.com/carlodri/)
* [@isuruf](https://github.com/isuruf/)
* [@jaimergp](https://github.com/jaimergp/)
* [@jakirkham](https://github.com/jakirkham/)
* [@marcoesters](https://github.com/marcoesters/)

