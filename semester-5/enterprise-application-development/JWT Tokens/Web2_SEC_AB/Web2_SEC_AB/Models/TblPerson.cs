using System;
using System.Collections.Generic;

namespace Web2_SEC_AB.Models;

public partial class TblPerson
{

    public int PkId { get; set; }

    public string? Name { get; set; }

    public int? Age { get; set; }

    public int? Salary { get; set; }
}
